"""Synthetic local files only. Digests test artifact binding, not visual quality."""
import base64
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from urllib.parse import quote
import zlib


REPO = Path(__file__).resolve().parents[1]
SKILL = Path(os.environ.get("ACADEMIC_WRITER_SKILL_DIR", REPO / "skills" / "academic-writer"))
SCRIPT = SKILL / "scripts" / "figure_review.py"
sys.path.insert(0, str(SCRIPT.parent))
import figure_review as art
sys.path.pop(0)


class FigureReviewTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.manifest = self.root / ".academic-writer" / "figures.json"
        self.manifest.parent.mkdir()
        self.row = dict(id="edge", kind="concept", purpose="innovation", reference="Field paper Fig. 5",
                        source="mesh.obj", inputs=["calibration.csv"], preview_page="draft.png",
                        candidates=[dict(layout=letter, prompt=letter+".txt", preview=letter+".png",
                                         synthetic="none", renderer="CAD") for letter in "ab"],
                        preview="a.png", synthetic="none", review="Checked opposing viewpoints",
                        reviews={role: role+".md" for role in ("visualist", "scientist", "editor")},
                        decision="accept")
        for path in ("mesh.obj", "calibration.csv", "a.txt", "b.txt", "a.png", "b.png", "draft.png",
                     "figure.pdf", "print.png", "authentic.jpg", "plot.py", *self.row["reviews"].values()):
            (self.root / path).write_text(path)
        (self.root / "view.drawio").write_text(
            '<mxfile><diagram><mxGraphModel><root><mxCell vertex="1"/></root></mxGraphModel></diagram></mxfile>')

    def run_check(self, stage="final"):
        self.manifest.write_text(json.dumps([self.row]))
        return art.check(self.manifest, self.root, stage)

    def approve(self):
        info = self.run_check("preview")["figures"][0]
        self.row.update(review_sha256=info["review_sha256"], approval="approved a.png | user#7",
                        approval_sha256=info["preview_sha256"])

    def finalize(self):
        self.row.update(final="figure.pdf", page="print.png", render_check="p2 at 85 mm, discernible edge")
        self.row["review_sha256"] = self.run_check()["figures"][0]["review_sha256"]
        self.row["render_sha256"] = self.run_check()["figures"][0]["render_sha256"]
        self.assertFalse(self.run_check()["errors"])

    def evidence(self):
        self.row = {k: self.row[k] for k in ("id", "reviews", "review", "decision", "synthetic")}
        self.row.update(kind="evidence", production="plot", source="calibration.csv", editable="plot.py")
        self.finalize()

    def test_read_only_preview_edit_final_and_cli(self):
        self.row["review_sha256"] = self.run_check("preview")["figures"][0]["review_sha256"]
        self.assertFalse(self.run_check("preview")["errors"])
        self.assertFalse(self.run_check("preview")["figures"][0]["editable_allowed"])
        self.assertIn("approval", str(self.run_check("edit")["errors"]))
        self.assertNotIn("approval", json.loads(self.manifest.read_text())[0])
        self.approve()
        self.assertTrue(self.run_check("edit")["figures"][0]["editable_allowed"])
        self.row["editable"] = "view.drawio"
        self.finalize()
        before = self.manifest.read_bytes()
        result = subprocess.run([sys.executable, "-B", str(SCRIPT), "--root", str(self.root), "--id", "edge"],
                                check=False, capture_output=True, encoding="utf-8")
        self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
        self.assertIn(str(self.root / "figure.pdf"), json.loads(result.stdout)["files"])
        self.assertEqual(self.manifest.read_bytes(), before)

    def test_targeted_invalidations(self):
        self.approve()
        self.row["editable"] = "view.drawio"
        self.finalize()
        for name in ("print.png", "figure.pdf", "authentic.jpg", "mesh.obj", "calibration.csv",
                     "a.png", "b.png", "a.txt", "b.txt", "draft.png", "editor.md", "scientist.md"):
            with self.subTest(name=name):
                file = self.root / name
                file.write_text("changed")
                errors = str(self.run_check()["errors"])
                self.assertEqual("approval" in errors, name == "a.png")
                self.assertEqual("render_sha256" in errors, name != "authentic.jpg")
                self.assertEqual("review_sha256" in errors, name not in ("print.png", "figure.pdf", "authentic.jpg"))
                file.write_text(name)

    def test_reject_duplicates_and_missing_reviews(self):
        self.row["candidates"][1]["layout"] = " A  "
        (self.root / "b.png").write_text("a.png")
        (self.root / "b.txt").write_text("a.txt")
        self.row["reviews"]["editor"] = "visualist.md"
        self.approve()
        errors = str(self.run_check("edit")["errors"])
        for field in ("layout", "preview", "prompt", "distinct review"):
            self.assertIn(field, errors)
        self.row["candidates"].pop()
        self.assertIn("insufficient", str(self.run_check("edit")["errors"]))
        self.row.update(purpose="support", decision="revise")
        self.assertIn("objection", str(self.run_check("edit")["errors"]))

    def test_disclosure_replacement_and_real_editability(self):
        self.row["candidates"][0]["synthetic"] = "placeholder"
        self.assertIn("visible", str(self.run_check("preview")["errors"]))
        self.row["candidates"][0]["marker"] = art.MARKER
        self.approve()
        self.row.update(synthetic="placeholder", editable="view.drawio")
        self.assertIn("replace", str(self.run_check()["errors"]))
        self.row.update(synthetic="illustration", replacement="a.png")
        for key in ("same placeholder", "rights", "policy", "disclosure"):
            self.assertIn(key, str(self.run_check()["errors"]))
        self.row.update(replacement="authentic.jpg", rights="author photo", policy="venue permits",
                        disclosure="Illustration in caption")
        self.finalize()
        (self.root / "view.drawio").write_text('<mxGraphModel><mxCell vertex="1" style="image=a"/></mxGraphModel>')
        self.assertIn("non-image", str(self.run_check()["errors"]))

    def test_compressed_drawio_checked_and_invalid_payload_rejected(self):
        self.approve()
        self.row["editable"] = "view.drawio"
        diagram = self.root / "view.drawio"
        xml = '<mxGraphModel><root><mxCell edge="1"/></root></mxGraphModel>'
        encoded = base64.b64encode(zlib.compress(quote(xml).encode())[2:-4]).decode()
        diagram.write_text(f"<mxfile><diagram>{encoded}</diagram></mxfile>")
        self.finalize()
        diagram.write_text("<mxfile><diagram>bogus</diagram></mxfile>")
        self.assertIn("invalid compressed", str(self.run_check()["errors"]))

    def test_evidence_binds_plot_script_data_and_reviews(self):
        self.evidence()
        self.assertFalse(self.run_check()["figures"][0]["editable_allowed"])
        (self.root / "plot.py").write_text("changed")
        self.assertIn("review_sha256", str(self.run_check()["errors"]))
        self.row.update(production="generated", synthetic="illustration", prompt="b.txt")
        for key in ("reproducible", "synthetic=none", "generated"):
            self.assertIn(key, str(self.run_check()["errors"]))

    def test_setup_and_illustrated_setup(self):
        self.evidence()
        self.row.update(kind="setup", production="photo", source="authentic.jpg")
        self.row.pop("editable")
        self.finalize()
        self.row.update(production="illustration")
        self.assertIn("insufficient", str(self.run_check()["errors"]))

    def test_bad_input_and_symlink(self):
        self.evidence()
        (self.root / "link").symlink_to(self.root / "a.png")
        for name in ["../bad", str(self.root / "a.png"), "link", None, []]:
            self.row["source"] = name
            self.assertTrue(self.run_check()["errors"])
        for data in ({}, [None], [self.row, self.row]):
            self.manifest.write_text(json.dumps(data))
            self.assertTrue(art.check(self.manifest)["errors"])
        self.manifest.write_text("[]")
        self.assertTrue(art.check(self.manifest, figure_id="absent")["errors"])
        self.assertFalse(art.check(self.manifest)["errors"])


if __name__ == "__main__":
    unittest.main()
