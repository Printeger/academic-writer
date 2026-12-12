"""Synthetic, offline calls through the real router. No credentials required."""

import hashlib
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
SKILL = Path(os.environ.get("ACADEMIC_WRITER_SKILL_DIR", ROOT / "skills" / "academic-writer"))
sys.path.insert(0, str(SKILL / "scripts"))
try:
    import routing
finally:
    sys.path.pop(0)


BRIEF = "第一段。\nClean manuscript.\n"
OUTPUT = "Review\n"
CALL = ("editor", "copyedit", "Gemini Sample", BRIEF)
ADAPTER = r"""
import json, os, sys
job = json.load(sys.stdin)
assert 'GEMINI_API_KEY' not in os.environ and 'OPENAI_API_KEY' not in os.environ
out = {key: job[key] for key in ['model', 'provider', 'effort']}
out.update(output='Review\n')
if job['model'] == "substitute":
    out['reported_model'] = 'different-route'
if job['model'] == "wrong-effort":
    out['reported_effort'] = 'high'
if job['model'] == "wrong-pass":
    out['pass'] = 'main'
if job['model'] == "dated":
    out.update(session_id="fresh-apicall", reported_model="dated-2026-02-12", effort_source="reported")
print(json.dumps(out))
"""


def native():
    return {
        "workflow": "academic-writer", "role": "editor", "pass": "copyedit", "backend": "native",
        "provider": "gemini", "requested_model": "Gemini Sample", "requested_effort": "medium",
        "reported_model": None, "reported_effort": None, "session_id": "fresh-host-1",
        "status": "completed", "brief_sha256": hashlib.sha256(BRIEF.encode()).hexdigest(),
        "output_sha256": hashlib.sha256(OUTPUT.encode()).hexdigest(),
    }


class RoutingTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.adapter = self.root / "mock"
        self.adapter.write_text("#!" + sys.executable + "\n" + ADAPTER, encoding="utf-8")
        self.adapter.chmod(0o700)

    def test_request_from_live_roles(self):
        self.assertEqual(routing.request(*CALL)["effort"], "medium")
        self.assertEqual(routing.request("scientist", "deep", None, BRIEF)["effort"], "xhigh")
        self.assertNotEqual(routing.request(*CALL)["instructions"],
                            routing.request("editor", "main", None, BRIEF)["instructions"])
        for role, mode in [("panel", "main"), ("editor", "instructions"),
                           ("architect", "deep"), ("scholar", "copyedit")]:
            with self.assertRaises(ValueError):
                routing.request(role, mode, None, BRIEF)

    def test_native_rejects_changed_inputs_or_claimed_identity(self):
        self.assertEqual(routing.validate(native(), *CALL, OUTPUT), [])
        self.assertTrue(routing.validate(native(), *CALL, OUTPUT.strip()))
        self.assertTrue(routing.validate(native(), *CALL[:-1], BRIEF.strip(), OUTPUT))
        self.assertTrue(routing.validate(native(), "editor", "main", CALL[2], BRIEF, OUTPUT))
        for field in native():
            malformed = native()
            del malformed[field]
            self.assertTrue(routing.validate(malformed, *CALL, OUTPUT), field)
        for field, value in [("status", "preview"), ("session_id", "unknown"),
                            ("session_id", " "), ("provider", "codex"), ("backend", "codex-cli"),
                            ("reported_model", "Gemini Sample-2026-02-30"),
                            ("reported_effort", "high"), ("reported_model", "other")]:
            self.assertTrue(routing.validate({**native(), field: value}, *CALL, OUTPUT), field)

    def test_no_call_on_unsupported_route_or_material(self):
        with patch("subprocess.Popen") as launch:
            for backend, kwargs in [
                ("adapter", {}), ("adapter", dict(authorized=True, images=["demo.png"])),
                ("native", dict(authorized=True)), ("codex-cli", dict(authorized=True)),
            ]:
                with self.assertRaises(ValueError):
                    routing.execute(*CALL, self.root, backend, adapter=self.adapter, **kwargs)
            with self.assertRaises(ValueError):
                routing.execute(*CALL, self.root, "codex-cli", authorized=True)
            with patch.dict(os.environ, {"OPENAI_API_KEY": "Clean manuscript."}):
                with self.assertRaises(ValueError):
                    self.adapter_call()
            launch.assert_not_called()

    def adapter_call(self, model=CALL[2]):
        return routing.execute("editor", "copyedit", model, BRIEF, self.root, "adapter",
                               adapter=self.adapter, authorized=True)

    @unittest.skipUnless(os.name == "posix", "requires executable POSIX script")
    def test_adapter_session_and_model_provenance(self):
        one, output = self.adapter_call()
        two, _ = self.adapter_call()
        self.assertEqual(output, OUTPUT)
        self.assertEqual(routing.validate(one, *CALL, output), [])
        self.assertNotEqual(one["session_id"], two["session_id"])
        self.assertEqual(one["session_source"], "local-invocation")
        self.assertIsNone(one["reported_effort"])
        self.assertIsNone(one["reported_model"])
        dated, _ = self.adapter_call("dated")
        self.assertEqual(dated["reported_effort"], "medium")
        self.assertEqual(dated["session_id"], "fresh-apicall")
        self.assertEqual(dated["reported_model"], "dated-2026-02-12")
        for name in ("substitute", "wrong-effort", "wrong-pass"):
            with self.assertRaises(ValueError):
                self.adapter_call(name)

    @unittest.skipUnless(os.name == "posix", "requires executable POSIX script")
    def test_cli_receipt_and_failure(self):
        if __package__:
            from .test_codex_dispatch import FAKE
        else:
            from test_codex_dispatch import FAKE
        fake = self.root / "fake-codex"
        fake.write_text(FAKE, encoding="utf-8")
        fake.chmod(0o700)
        image = self.root / "composition.png"
        image.write_bytes(b"synthetic")
        brief = "A\r\nB\n"
        args = ("scientist", "deep", "mock-codex", brief)
        with patch.dict(os.environ, {"CODEX_BIN": str(fake), "AW_FAKE_MODE": "ok"}):
            report, text = routing.execute(*args, self.root, "codex-cli", authorized=True, images=[image])
            self.assertEqual(routing.validate(report, *args, text), [])
            self.assertEqual(report["session_id"], "fake-id")
            self.assertEqual(report["reported_effort"], "xhigh")
            self.assertEqual(report["image_sha256"], [hashlib.sha256(image.read_bytes()).hexdigest()])
            self.assertEqual(text, "advice")
            with patch.dict(os.environ, {"AW_FAKE_MODE": "fail"}), self.assertRaises(ValueError):
                routing.execute(*args, self.root, "codex-cli", authorized=True)


if __name__ == "__main__":
    unittest.main()
