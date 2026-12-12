"""Offline tests with a fake executable; never contact a provider."""
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

REPO = Path(__file__).resolve().parents[1]
SKILL = Path(os.environ.get("ACADEMIC_WRITER_SKILL_DIR", REPO / "skills/academic-writer"))
SOURCE = SKILL / "scripts/codex_dispatch.py"
SPEC = importlib.util.spec_from_file_location("aw_codex_dispatch", SOURCE)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

FAKE = '''#!/usr/bin/env python3
import json, os, sys
from pathlib import Path
args = sys.argv[1:]
if args == ['--version']:
    print('codex-cli fake')
elif args == ['exec', '--help']:
    print('--ignore-user-config --skip-git-repo-check --sandbox --json --output-last-message --model --config --cd')
elif args == ['login', 'status']:
    sys.exit(int(os.environ.get('AW_FAKE_LOGIN_FAIL', '0')))
else:
    assert args[0] == 'exec' and '--ignore-user-config' in args
    assert args[args.index('--sandbox')+1] == 'read-only'
    assert Path.cwd() == Path(args[args.index('-C')+1])
    assert 'Academic Writer only.' in sys.stdin.read()
    effort = next(a.split('=')[1].strip('"') for a in args if a.startswith('model_reasoning_effort='))
    mode = os.environ.get('AW_FAKE_MODE', 'ok')
    if mode == 'fail':
        print(json.dumps({'type':'turn.failed'})); sys.exit(1)
    print(json.dumps({'type':'thread.started','thread_id':'fake-id','model':'wrong' if mode=='mismatch' else args[args.index('-m')+1],'reasoning_effort':effort}))
    if mode == 'duplicate':
        print(json.dumps({'type':'thread.started', 'thread_id':'replay'}))
    if mode == 'malformed':
        print('[]')
    Path(args[args.index('--output-last-message')+1]).write_text('advice')
    if mode != 'incomplete':
        print(json.dumps({'type':'turn.completed'}))
'''


class NativeRouteTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.fake = self.root / 'codex'
        self.fake.write_text(FAKE)
        self.fake.chmod(0o700)
        self.brief = self.root / 'brief.txt'
        self.brief.write_text('Review synthetic evidence only.')
        self.other = self.root / '.maverick'
        self.other.mkdir()
        (self.other / 'STATE.md').write_text('untouched')

    def tearDown(self):
        self.assertEqual((self.other / 'STATE.md').read_text(), 'untouched')
        self.assertEqual(list(self.other.iterdir()), [self.other / 'STATE.md'])
        self.tmp.cleanup()

    def call(self, *args, env=None):
        return subprocess.run([sys.executable, str(SOURCE), '--codex-bin', str(self.fake), *args], capture_output=True, text=True, env={**os.environ, **(env or {})})

    def run_role(self, role='scientist', *extra, env=None):
        return self.call('run', role, '--root', str(self.root), '--brief', str(self.brief), '--authorized', *extra, env=env)

    def test_doctor_no_model_call(self):
        result = self.call('doctor')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)['model_probe'], 'not_run')
        self.assertFalse((self.root / '.academic-writer').exists())

    def test_login_missing(self):
        self.assertEqual(self.call('doctor', env={'AW_FAKE_LOGIN_FAIL':'1'}).returncode, 2)

    def test_requires_authorization(self):
        result = self.call('run','scientist','--root',str(self.root),'--brief',str(self.brief))
        self.assertEqual(result.returncode, 2)
        self.assertFalse((self.root / '.academic-writer').exists())

    def test_high_and_deep(self):
        for role, flags, effort in [('visualist', [], 'high'), ('scientist', ['--deep'], 'xhigh'), ('skeptic', [], 'high')]:
            result = self.run_role(role, *flags)
            self.assertEqual(result.returncode, 0, result.stderr)
            report = json.loads(result.stdout)
            self.assertEqual(report['requested_effort'], effort)
            self.assertEqual(report['reported_effort'], effort)
            self.assertEqual(report['backend'], 'codex-cli')
            self.assertEqual((Path(report['record'])/'result.md').read_text(), 'advice')

    def test_incompatible_role_pass(self):
        self.assertEqual(self.run_role('visualist','--deep').returncode, 2)

    def test_failures_not_substituted(self):
        for mode in ('fail','mismatch','incomplete','duplicate','malformed'):
            result = self.run_role('skeptic', env={'AW_FAKE_MODE':mode})
            self.assertEqual(result.returncode, 2, result.stderr)
            report = json.loads(result.stdout)
            self.assertEqual(report['status'], 'failed')
            self.assertFalse((Path(report['record'])/'result.md').exists())

    def test_other_workflow_evidence_rejected(self):
        self.assertEqual(self.run_role('scientist','--evidence',str(self.other/'STATE.md')).returncode, 2)


if __name__ == '__main__':
    unittest.main()
