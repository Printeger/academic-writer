"""Offline role planning, dispatch and isolation checks. No provider calls."""

import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


REPO = Path(__file__).resolve().parents[1]
SKILL = Path(os.environ.get("ACADEMIC_WRITER_SKILL_DIR", REPO / "skills" / "academic-writer"))
RUNNER = SKILL / "scripts" / "role.py"

FAKE = r"""
import json, os, sys, time
request = json.load(sys.stdin)
assert 'PRIVATE_ENV' not in os.environ and 'PYTHONPATH' not in os.environ
assert os.getcwd() == os.path.realpath(os.environ['HOME'])
keys = [k for k in os.environ if k.endswith('_API_KEY')]
report = {k: request[k] for k in ('provider', 'model', 'effort')}
report.update(output=request['brief'], ignored='do not pass this through')
if __file__.endswith('provider_api.py'):
    assert keys == [('GEMINI' if request['provider']=='gemini' else 'OPENAI') + '_API_KEY']
    report.update(effort_source='requested', reported_model=request['model']+'-snapshot')
else:
    assert not keys
print('private diagnostics', file=sys.stderr)
action = request['model']
if action.startswith('panel-'):
    from pathlib import Path
    role = request['role']
    folder = Path(__file__).parent
    (folder / (role + '.started')).touch(exist_ok=False)
    if role == 'editor':
        assert len(list(folder.glob('*.done'))) == 5
    else:
        # Each specialist waits for its peers, so sequential dispatch would fail.
        deadline = time.monotonic() + 3
        while len(list(folder.glob('*.started'))) < 5:
            assert time.monotonic() < deadline
            time.sleep(.01)
        report['output'] = role + ' | ' + request['brief']
    if action == 'panel-fail-' + role:
        sys.exit(7)
    (folder / (role + '.done')).touch(exist_ok=False)
if action in ('provider', 'model', 'effort', 'effort_source'):
    report[action] = 'silent-fallback'
if action == 'empty':
    report['output'] = ' '
if action == 'delay':
    time.sleep(15)
if action == 'failure':
    sys.exit(7)
print('invalid' if action == 'invalid' else json.dumps(report))
"""


class RoleTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name).resolve()
        self.brief = root / "brief.txt"
        self.text = "请核对这项结果。 \\cite{demo} $(echo literal)"
        self.brief.write_text(self.text, encoding="utf-8")
        self.env = dict(os.environ, GEMINI_API_KEY="mock-g", OPENAI_API_KEY="mock-o",
                        PRIVATE_ENV="not exported")
        # A fake sibling adapter exercises the exact built-in dispatch path.
        self.runner = root / "scripts" / "role.py"
        self.runner.parent.mkdir()
        shutil.copyfile(RUNNER, self.runner)
        (root / "assets").mkdir()
        shutil.copyfile(SKILL / "assets" / "roles.json", root / "assets" / "roles.json")
        self.api = self.runner.with_name("provider_api.py")
        self.api.write_text(FAKE, encoding="utf-8")

    def call(self, role, *args):
        return subprocess.run([sys.executable, "-I", str(self.runner), role, "--brief",
                               str(self.brief), *map(str, args)], env=self.env, timeout=8,
                              capture_output=True, encoding="utf-8", check=False)

    def test_offline_default_and_passes(self):
        for role in ("editor", "scholar", "architect", "scientist", "visualist", "skeptic"):
            result = self.call(role)
            self.assertEqual(result.returncode, 0, result.stderr)
            payload = json.loads(result.stdout)
            self.assertEqual(payload["status"], "preview")
            job = payload["request"]
            expected = "gemini" if role in {"editor", "scholar", "architect"} else "codex"
            self.assertEqual((job["role"], job["provider"], job["effort"]), (role, expected, "high"))
            self.assertIsNone(job["model"])
            self.assertEqual(job["brief"], self.text)
            self.assertTrue(job["instructions"])
        for role, flag, effort in [("editor", "--copyedit", "medium"),
                                   ("scientist", "--deep", "xhigh"),
                                   ("skeptic", "--deep", "xhigh")]:
            job = json.loads(self.call(role, flag).stdout)["request"]
            self.assertEqual((job["pass"], job["effort"]), (flag[2:], effort))

    def test_invalid_requests_never_dispatch(self):
        for args in [("--adapter", self.api), ("--model", "m", "--adapter", "relative"),
                     ("--deep",), ("--timeout", "0"), ("--copyedit", "--deep")]:
            self.assertEqual(self.call("editor", *args).returncode, 2)
        self.assertEqual(self.call("scholar", "--copyedit").returncode, 2)
        del self.env["GEMINI_API_KEY"]
        result = self.call("editor", "--adapter", self.api, "--model", "m")
        self.assertIn("GEMINI_API_KEY", result.stderr)
        self.assertFalse(result.stdout)
        self.brief.write_bytes(b"\xff\x00")
        self.assertEqual(self.call("editor").returncode, 2)

    def test_scoped_mock_api_and_metadata(self):
        for role in ("architect", "visualist"):
            result = self.call(role, "--adapter", self.api, "--model", "mock")
            self.assertEqual(result.returncode, 0, result.stderr)
            payload = json.loads(result.stdout)
            self.assertEqual(payload["status"], "adapter_reported")
            self.assertEqual(payload["output"], self.text)
            self.assertEqual(payload["reported_model"], "mock-snapshot")
            self.assertEqual(payload["effort_source"], "requested")
            self.assertNotIn("ignored", payload)
            self.assertFalse(result.stderr)

    def test_no_fallback_or_diagnostic_leak(self):
        for action in ("provider", "model", "effort", "effort_source", "invalid", "empty",
                       "failure", "delay"):
            result = self.call("editor", "--adapter", self.api, "--model", action, "--timeout", 1)
            self.assertEqual(result.returncode, 2)
            self.assertFalse(result.stdout)
            self.assertNotIn("private diagnostics", result.stderr)
            if action == "delay":
                self.assertIn("timed out", result.stderr)
            if action == "failure":
                self.assertIn("mismatch", result.stderr)

    def panel_args(self, gemini="panel-g", openai="panel-o"):
        return ("--adapter", self.api, "--share-reviews",
                "--gemini-model", gemini, "--openai-model", openai)

    def test_panel_preview_and_preflight(self):
        preview = json.loads(self.call("panel").stdout)
        self.assertEqual(preview["status"], "preview")
        self.assertEqual(preview["brief"], self.text)
        self.assertEqual(len(preview["requests"]), 6)
        args = self.panel_args()
        for bad in (args[:2] + args[3:], args[:-2], args[:3] + args[-2:],
                    (*args, "--deep"), (*args, "--copyedit"), (*args, "--model", "m")):
            self.assertEqual(self.call("panel", *bad).returncode, 2)
        self.assertEqual(self.call("scholar", *args).returncode, 2)
        self.assertEqual(self.call("panel", *self.panel_args(openai="../invalid")).returncode, 2)
        self.brief.write_text(self.text + " mock-o", encoding="utf-8")
        result = self.call("panel", *args)
        self.assertEqual(result.returncode, 2)
        self.assertNotIn("mock-o", result.stderr + result.stdout)
        self.brief.write_text(self.text, encoding="utf-8")
        del self.env["GEMINI_API_KEY"]
        self.assertEqual(self.call("panel", *args).returncode, 2)
        self.assertFalse(list(self.api.parent.glob("*.started")))

    def test_parallel_panel_then_editor(self):
        result = self.call("panel", *self.panel_args())
        self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
        out = json.loads(result.stdout)
        self.assertEqual(out["status"], "adapter_reported")
        self.assertEqual(out["errors"], {})
        self.assertEqual(len(list(self.api.parent.glob("*.done"))), 6)
        reports = out["specialists"]
        self.assertEqual(set(reports), {"scholar", "architect", "visualist", "scientist", "skeptic"})
        for role, report in reports.items():
            self.assertEqual(report["model"], "panel-g" if role in {"scholar", "architect"} else "panel-o")
            self.assertEqual(report["output"], role + " | " + self.text)
        self.assertEqual(out["editor"]["model"], "panel-g")
        self.assertEqual(json.loads(out["editor"]["output"]), {
            "original_brief": self.text,
            "advisory_reviews": {r: v["output"] for r, v in reports.items()},
        })

    def test_panel_member_failure_skips_editor(self):
        result = self.call("panel", *self.panel_args(openai="panel-fail-skeptic"))
        self.assertEqual(result.returncode, 2)
        out = json.loads(result.stdout)
        self.assertEqual(out["status"], "partial")
        self.assertEqual(set(out["errors"]), {"skeptic"})
        self.assertEqual(len(out["specialists"]), 4)
        self.assertIsNone(out["editor"])
        self.assertFalse((self.api.parent / "editor.started").exists())

    def test_panel_editor_failure_keeps_reviews(self):
        result = self.call("panel", *self.panel_args(gemini="panel-fail-editor"))
        self.assertEqual(result.returncode, 2)
        out = json.loads(result.stdout)
        self.assertEqual(out["status"], "partial")
        self.assertEqual(set(out["errors"]), {"editor"})
        self.assertEqual(len(out["specialists"]), 5)
        self.assertIsNone(out["editor"])

    @unittest.skipUnless(os.name == "posix", "requires executable POSIX script")
    def test_external_executable_has_no_keys_or_shell(self):
        adapter = self.api.with_name("custom $adapter")
        adapter.write_text("#!" + sys.executable + "\n" + FAKE, encoding="utf-8")
        adapter.chmod(0o700)
        result = self.call("skeptic", "--adapter", adapter, "--model", "mock", "--deep")
        self.assertEqual(result.returncode, 0, result.stderr)
        payload = json.loads(result.stdout)
        self.assertEqual((payload["role"], payload["effort"]), ("skeptic", "xhigh"))
        self.assertEqual(payload["output"], self.text)
        self.assertNotIn("reported_model", payload)
        self.assertEqual(self.brief.read_text(encoding="utf-8"), self.text)
