"""Local integration from reading through proof. Session receipts are synthetic fixtures."""
import base64
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

REPO = Path(__file__).resolve().parents[1]
SKILL = Path(os.environ.get("ACADEMIC_WRITER_SKILL_DIR", REPO / "skills" / "academic-writer"))
SCRIPTS = SKILL / "scripts"
sys.path.insert(0, str(SCRIPTS))
import coordinator as co
import workflow_state as ws
import quality_gate
import paper
from test_paper import paper as reading_row


class Studio(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.folder = self.root / paper.DIR
        (self.folder / "dispatch").mkdir(parents=True)
        (self.folder / "dispatch/previous").write_text("preserved")
        paper.initialize(self.root)
        self.assertEqual((self.folder / "dispatch/previous").read_text(), "preserved")
        for path in self.folder.glob("*.md"):
            path.write_text("Private plan " + path.stem)
        self.write("method.md", "A sensing window.\n<!-- Private log -->")
        self.write("source.md", "A measured difference.")
        self.write("voice.txt", "A bright line.")
        self.write("main.tex", "\\input{intro}\n% Private comment\nResults.\n")
        self.write("intro.tex", "Clean revised paper.")
        paper.save(self.folder / "corpus.json", [reading_row(i) for i in range(10)])
        for stage in ("scope", "reading", "plan"):
            self.book(stage)
        self.state = ws.start(self.root, "main.tex", "demo-g", "demo-c", voice="voice.txt")
        self.s = self.state
        self.s["chapters"]["method"] = dict(context=["source.md"], purpose="Explain windows",
                                            scientist=True, visualist=False, reuse=None)
        self.count = 0

    def write(self, path, text):
        (self.root / path).write_text(text, encoding="utf-8")

    def book(self, name, *args):
        self.cli("paper", "record", name, "--note", "Examined test material", *args)

    def cli(self, script, *args, code=0):
        command = [sys.executable, "-B", str(SCRIPTS / (script + ".py")), "--root", str(self.root), *args]
        run = subprocess.run(command, capture_output=True, text=True)
        self.assertEqual(run.returncode, code, run.stderr + run.stdout[:700])
        return json.loads(run.stdout) if run.stdout else run.stderr

    def fixture(self, job, output, session=None):
        self.count += 1
        req = job["request"]
        return dict(workflow="academic-writer", role=req["role"], provider=req["provider"],
                    backend="native", requested_model=req["model"], requested_effort=req["effort"],
                    reported_model=None, reported_effort=None, session_id=session or "fixture-" + str(self.count),
                    status="completed", brief_sha256=job["brief_sha256"], image_sha256=job["image_sha256"],
                    output_sha256=hashlib.sha256(output.encode()).hexdigest(), **{"pass": req["pass"]})

    def advance(self, stop=None):
        for key, task in co.graph(self.s).items():
            if key == stop:
                break
            if key in self.s["records"]:
                continue
            if not task["role"]:
                co.capture(self.root, self.s, key, "Test-only checkpoint", source="method.md" if
                           key.endswith(".draft") else None, decision="write-through" if key == "decision" else None)
            else:
                job = co.prepare(self.root, self.s, key)[1]
                output = "Private advice on " + key
                co.record_run(self.root, self.s, key, self.fixture(job, output), output)

    def finish(self):
        self.advance()
        self.book("draft", "--track", "main.tex", "--track", "intro.tex")
        self.book("review")
        self.book("art")
        ws.commit(self.root, self.s)

    def test_edition_change_reopens_proof_and_lint_without_polluting_corpus(self):
        self.finish()
        result = self.cli("quality_gate")
        self.assertFalse(result["check_records_incomplete"])
        self.assertIn("critic", result["model_or_effort_unreported"])
        self.assertEqual(result["design"], "write-through")
        self.write("intro.tex", "Changed (explanation); more.")
        result = self.cli("quality_gate", code=1)
        self.assertEqual(result["mechanical"]["blocking"], 2)
        self.assertEqual(result["pending_or_stale"]["proof"]["status"], "stale")
        self.assertNotIn("idea.editor", result["pending_or_stale"])

    def test_clean_readers_and_handoff(self):
        self.advance("chapter.method.reverse")
        def prompt(key):
            return co.prepare(self.root, self.s, key)[1]["request"]
        reverse = prompt("chapter.method.reverse")
        self.assertIn("sensing window", reverse["brief"])
        self.assertNotIn("Private", reverse["brief"])
        self.assertNotIn("Explain windows", reverse["brief"])
        self.advance("chapter.method.compare")
        self.assertIn("Private plan", prompt("chapter.method.compare")["brief"])
        self.advance("critic")
        job = prompt("critic")
        self.assertEqual((job["role"], job["pass"], job["effort"]), ("editor", "copyedit", "medium"))
        self.assertNotIn("Private", job["brief"])
        self.assertIn("bright line", job["brief"])
        self.assertIn("Clean revised paper", job["brief"])
        self.advance("author")
        self.assertIn("Private advice on critic", prompt("author")["brief"])
        self.assertEqual(prompt("author")["effort"], "high")

    def test_no_invented_approval_or_missing_context(self):
        self.advance("decision")
        with self.assertRaises(ValueError):
            co.capture(self.root, self.s, "decision", "Planned")
        with self.assertRaises(ValueError):
            co.prepare(self.root, self.s, "chapter.method.write")
        self.advance("literary")
        ws.change_issue(self.root, self.s, "proof1", "open", "Claim lacks proof", ["intro.tex"], "gap")
        with self.assertRaises(ValueError):
            co.capture(self.root, self.s, "literary", "Tried to move ahead")

    def test_replay_and_stale_receipt_blocked(self):
        self.advance("idea.architect")
        name = "idea.architect"
        job = co.prepare(self.root, self.s, name)[1]
        output = "Narrative alternative"
        rc = self.fixture(job, output, "fixture-1")
        with self.assertRaisesRegex(ValueError, "already recorded"):
            co.record_run(self.root, self.s, name, rc, output)
        rc["session_id"] = "separate"
        co.record_run(self.root, self.s, name, rc, output)
        self.s["records"][name]["output"] += " tampered"
        self.assertEqual(co.inspect(self.root, self.s)[name]["status"], "stale")

    def test_targeted_change_and_frozen_rounds(self):
        self.s["chapters"]["intro"] = dict(context=[], purpose="Explain why", reuse="A1 sec 3",
                                           scientist=False, visualist=False)
        self.finish()
        self.write("source.md", "Corrected denominator")
        result = quality_gate.assess(self.root)
        self.assertIn("chapter.method.write", result["pending_or_stale"])
        self.assertIn("critic", result["pending_or_stale"])
        self.assertNotIn("chapter.intro.write", result["pending_or_stale"])
        self.assertNotIn("chapter.intro.scholar", co.graph(self.s))
        self.assertNotIn("idea.editor", result["pending_or_stale"])

    def test_issue_resolution_recheck_and_stop(self):
        def issue(action, how="Corrected paired denominator"):
            ws.change_issue(self.root, self.s, "e1", action, how, ["source.md"], "error")
        issue("open")
        for action in ("rejected", "open", "fixed"):
            with self.assertRaises(ValueError):
                issue(action)
        self.write("source.md", "Corrected paired cohort")
        issue("fixed")
        self.assertFalse(ws.issue_checks(self.root, self.s))
        with self.assertRaises(ValueError):
            issue("open")
        self.write("source.md", "Changed again")
        self.assertIn("e1", ws.issue_checks(self.root, self.s))
        issue("open")

        self.write("source.md", "Changed claim now checked")
        issue("fixed")
        self.write("source.md", "Same claim, different typography")
        issue("reverified", "Verified the same repaired count after typography change")
        self.assertFalse(ws.issue_checks(self.root, self.s))

    def test_blind_reading_order_and_print_dependencies(self):
        self.write("main.tex", r"First. \input{intro} Middle. \input{more} Last.")
        self.write("more.tex", "Second included passage.")
        self.assertEqual(ws.snapshot(self.root, "main.tex")["reading"].split(),
                         "First. Clean revised paper. Middle. Second included passage. Last.".split())
        self.s["chapters"]["method"]["visualist"] = True
        self.advance("chapter.method.draft")
        with self.assertRaisesRegex(ValueError, "placed preview"):
            co.capture(self.root, self.s, "chapter.method.draft", "No image", source="method.md")
        self.s["pdf"] = "proof.pdf"
        (self.root / "working.png").write_bytes(base64.b64decode(
            "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+yJRkAAAAASUVORK5CYII="))
        co.capture(self.root, self.s, "chapter.method.draft", "Placed", source="method.md", images=["working.png"])
        self.advance("review")
        with self.assertRaisesRegex(ValueError, "page images"):
            co.capture(self.root, self.s, "review", "No images")

    def test_undeclared_art_and_missing_pdf(self):
        self.write("intro.tex", r"Test \includegraphics{result.png}")
        self.advance("review")
        with self.assertRaisesRegex(ValueError, "page images"):
            co.capture(self.root, self.s, "review", "No pages")
        ws.commit(self.root, self.s)
        self.assertIn("result.png", quality_gate.assess(self.root)["mechanical"]["coverage"][0])
        self.write("intro.tex", "Unillustrated text")
        self.finish()
        co.reopen(self.s, "proof", "Inspect the rendered paper")
        self.s["pdf"] = "missing.pdf"
        with self.assertRaises(ValueError):
            co.capture(self.root, self.s, "proof", "Invalid PDF")

    def test_authorized_mock_adapter_records_invocation_and_round_trip(self):
        api = self.root / "adapter"
        api.write_text("#!" + sys.executable + "\n" + """
import json, sys
job = json.load(sys.stdin)
assert job["role"] == "scholar" and "prior" in job["instructions"].lower()
out = {key: job[key] for key in ("model", "effort", "provider")}
print(json.dumps(dict(out, output="Test advisory")))
""")
        api.chmod(0o700)
        ws.commit(self.root, self.s)
        self.cli("coordinator", "run", "idea.scholar", "--backend", "adapter",
                 "--adapter", str(api), "--authorized")
        rec = self.cli("coordinator", "result", "idea.scholar")["record"]
        self.assertEqual(rec["output"], "Test advisory")
        self.assertEqual(rec["receipt"]["session_source"], "local-invocation")
        self.assertIsNone(rec["receipt"]["reported_effort"])

    def test_native_cli_and_scoped_deep_request(self):
        go = lambda *args, **kw: self.cli("coordinator", *args, **kw)
        go("start", "--entry", "main.tex", "--gemini", "gee", "--codex", "cee")
        go("chapter", "methods", "--purpose", "Explain timing", "--technical")
        self.assertIn("idea.scientist", go("status")["ready"])
        job = go("brief", "idea.scientist", "--deep")
        self.assertEqual(job["request"]["effort"], "xhigh")
        self.write("advice.txt", "Review.")
        self.write("receipt.json", json.dumps(self.fixture(job, "Review.")))
        go("import", "idea.scientist", "--output", "advice.txt", "--receipt", "receipt.json")
        self.assertEqual(go("result", "idea.scientist")["status"]["status"], "recorded")
        err = go("run", "idea.visualist", "--backend", "codex-cli", code=1)
        self.assertIn("authorization", err)
        self.assertNotIn("Traceback", err)
        self.assertIn("idea.visualist", go("status")["ready"])


if __name__ == "__main__":
    unittest.main()
