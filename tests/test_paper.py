"""Exercise the installed project notebook with synthetic material and no network."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILL = Path(os.environ.get("ACADEMIC_WRITER_SKILL_DIR", ROOT / "skills" / "academic-writer"))
SCRIPT = SKILL / "scripts" / "paper.py"


def paper(i):
    return dict(id="a" + str(i), title="Synthetic source " + str(i), venue="Fixture 2025",
                url="https://example.org/item/" + str(i), doi="10.1234/fixture." + str(i),
                version="publisher", accessed="2026-12-10", fit="Task match", origin="current", access="sections",
                locator="§3", move="Open with contrast", transfer="Show the boundary first",
                figure="Fig. 2", visual="Two aligned views")


class PaperTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.base = self.root / ".academic-writer"
        self.foreign = self.root / ".maverick"
        self.foreign.mkdir()
        (self.foreign / "STATE.md").write_text("unchanged")
        self.cli("init")
        self.state = self.base / "STATE.json"

    def cli(self, *args, fail=False):
        cmd = [sys.executable, str(SCRIPT), "--root", str(self.root), *args]
        result = subprocess.run(cmd, capture_output=True, text=True, check=False)
        self.assertEqual(result.returncode, 2 if fail else 0, (args, result.stderr))
        if fail:
            self.assertNotIn("Traceback", result.stderr)
            return result.stderr
        return json.loads(result.stdout)

    def record(self, stage, *args, fail=False):
        return self.cli("record", stage, "--note", "Inspected a fixture", *args, fail=fail)

    def write(self, name, obj):
        (self.base / (name + ".json")).write_text(json.dumps(obj), encoding="utf-8")

    def scope(self):
        for note in self.base.glob("*.md"):
            note.write_text("Example for " + note.name, encoding="utf-8")
        self.record("scope")

    def draft(self):
        self.scope()
        self.write("corpus", [paper(i) for i in range(10)])
        self.record("reading")
        (self.root / "data.csv").write_text("coverage\n7\n")
        self.record("plan", "--track", "data.csv")
        (self.root / "paper.tex").write_text("Synthetic draft")
        self.record("draft", "--track", "paper.tex")

    def test_local_scope_resumption_no_clobber_or_external_workflow(self):
        before = self.state.read_bytes()
        self.cli("init", fail=True)
        self.assertIn("Unfilled", self.record("scope", fail=True))
        self.assertIn("scope", self.record("reading", fail=True))
        self.assertEqual(self.cli("status")["next"], "scope")
        self.assertEqual(before, self.state.read_bytes())
        self.assertEqual({p.name for p in self.root.iterdir()}, {".academic-writer", ".maverick"})
        self.assertEqual((self.foreign / "STATE.md").read_text(), "unchanged")
        self.assertEqual(len(list(self.foreign.iterdir())), 1)
        self.assertFalse((SKILL / "references" / "maverick.md").exists())
        self.scope()
        self.assertIn("Foreign", self.record("scope", "--track", ".maverick/STATE.md", fail=True))
        self.assertEqual((self.foreign / "STATE.md").read_text(), "unchanged")

    def test_distinguish_cached_from_current(self):
        self.scope()
        self.write("corpus", [dict(paper(i), access="full", origin="current" if i < 7 else "notes")
                              for i in range(12)])
        info = self.cli("status")["reading"]
        self.assertEqual([info[k] for k in ("full_reads", "visual_records", "prior_notes")], [7, 7, 5])
        self.assertTrue(info["shortfall"])

    def test_legacy_notes_need_origin_before_counting_as_current(self):
        self.scope()
        row = paper(0)
        del row["origin"]
        self.write("corpus", [row])
        info = self.cli("status")["reading"]
        self.assertEqual((info["unattributed"], info["body_records"], info["visual_records"]), (1, 0, 0))

    def test_reading_coverage_and_honest_shortfall(self):
        self.scope()
        entries = [paper(i) for i in range(12)]
        entries[0].update(access="abstract", visual="")
        entries[1].update(access="metadata", visual="")
        entries[2].update(visual="")
        self.write("corpus", entries)
        summary = self.cli("status")["reading"]
        self.assertEqual((summary["body_records"], summary["visual_records"]), (10, 9))
        self.assertIn("shortfall", self.record("reading", fail=True))
        self.record("reading", "--partial", "Visual access limited")
        self.record("plan")
        self.assertEqual(self.cli("status")["stages"]["reading"]["status"], "partial")
        self.assertIn("Invalid partial", self.record("plan", "--partial", "not allowed", fail=True))
        entries[2] = paper(2)
        self.write("corpus", entries)
        self.record("reading")
        self.assertEqual(self.cli("status")["stages"]["plan"]["status"], "stale")

    def test_abstract_only_and_duplicate_versions(self):
        self.scope()
        self.write("corpus", [dict(paper(1), access="abstract")])
        self.assertIn("abstract", self.record("reading", "--partial", "offline", fail=True))
        for change in [dict(doi="https://doi.org/10.1234/FIXTURE.1"), dict(title="Synthetic source 1!"),
                       dict(url=paper(1)["url"]), dict(id="A1")]:
            self.write("corpus", [paper(1), dict(paper(2), **change)])
            self.assertIn("duplicate", self.record("reading", fail=True).lower())

    def test_change_detection_propagates_and_preserves_independent_reading(self):
        self.draft()
        self.record("review")
        self.record("art")
        target = self.root / "target.pdf"
        target.write_text("Synthetic target")
        self.record("submission", "--track", target.name)
        self.assertIsNone(self.cli("status")["next"])
        (self.root / "data.csv").write_text("coverage\n10\n")
        status = self.cli("status")
        self.assertEqual(status["ready_to_revisit"], ["plan"])
        self.assertEqual(status["stages"]["reading"]["status"], "recorded")
        for name in ("plan", "draft", "art", "review", "submission"):
            self.assertEqual(status["stages"][name]["status"], "stale")
        self.assertIn("data.csv", status["stages"]["plan"]["recheck"])
        self.record("submission", "--track", target.name, fail=True)
        self.record("plan")
        self.assertEqual(self.cli("status")["next"], "draft")
        self.record("draft")
        self.assertEqual(self.cli("status")["ready_to_revisit"], ["art", "review"])
        self.assertIn("data.csv", json.loads(self.state.read_text())["records"]["plan"]["files"])

    def test_visual_author_decision_and_changed_preview(self):
        self.draft()
        for f in ("source.jpg", "v1.png", "v2.png", "page.pdf", "art.drawio"):
            (self.root / f).write_bytes(f.encode())
        item = dict(id="view", kind="concept", source="source.jpg", preview="v1.png",
                    review="checked v1", approval="", synthetic="none", final="page.pdf",
                    editable="art.drawio", render_check="paper p2")
        self.write("figures", [item])
        self.record("review")
        self.assertIn("approval", self.record("art", fail=True))
        item.update(approval="approved v1.png | decisions.md#v1",
                    approval_sha256=hashlib.sha256(b"v1.png").hexdigest())
        self.write("figures", [item])
        self.record("art")
        self.assertEqual(self.cli("status")["stages"]["review"]["status"], "stale")
        (self.root / "v1.png").write_bytes(b"changed in place")
        self.assertEqual(self.cli("status")["stages"]["art"]["status"], "stale")
        self.assertIn("approval", self.record("art", fail=True))
        item.update(preview="v2.png", approval_sha256=hashlib.sha256(b"v2.png").hexdigest())
        self.write("figures", [item])
        self.assertIn("approval", self.record("art", fail=True))
        (self.root / "v2.png").unlink()
        self.assertIn("v2.png", self.cli("status")["art_issues"][0])

    def test_no_generated_results_or_final_placeholders(self):
        self.draft()
        plot = dict(id="curve", kind="evidence", source="data.csv", synthetic="none",
                    final="curve.svg", review="checked data", render_check="p 3 checked")
        (self.root / "curve.svg").write_text("Synthetic test path")
        self.write("figures", [plot])
        self.record("art")
        self.write("figures", [dict(plot, synthetic="illustration")])
        self.assertIn("no synthetic evidence", self.record("art", fail=True))
        self.write("figures", [dict(plot, kind="setup", synthetic="placeholder")])
        self.assertIn("Synthetic placeholder", self.record("art", fail=True))
        self.write("figures", [dict(plot, kind="concept", synthetic="illustration")])
        self.assertIn("disclosure", self.record("art", fail=True))

    def test_reject_untracked_draft_traversal_and_symlink(self):
        self.scope()
        self.record("reading", "--partial", "Explicit offline brief")
        self.record("plan")
        self.record("draft", fail=True)
        before = self.state.read_bytes()
        for path in ["../input", str(self.state), ".academic-writer/STATE.json"]:
            self.record("draft", "--track", path, fail=True)
        if hasattr(os, "symlink"):
            (self.root / "escape").symlink_to(self.state)
            self.record("draft", "--track", "escape", fail=True)
        self.assertEqual(self.state.read_bytes(), before)


if __name__ == "__main__":
    unittest.main()
