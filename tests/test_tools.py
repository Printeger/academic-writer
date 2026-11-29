"""Small integration tests for manuscript protection and safe installation."""

import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


REPO = Path(__file__).resolve().parents[1]
SKILL_DIR = Path(os.environ.get("ACADEMIC_WRITER_SKILL_DIR", str(REPO / "skills" / "academic-writer")))
CHECKER = SKILL_DIR / "scripts" / "manuscript_check.py"
INSTALLER = REPO / "tools" / "install.py"


def run(script, *args):
    return subprocess.run([sys.executable, str(script), *map(str, args)], text=True, capture_output=True, check=False)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class ManuscriptCheckTests(unittest.TestCase):
    def test_author_queries_and_known_template_placeholders(self):
        with tempfile.TemporaryDirectory() as temp:
            text = Path(temp) / "draft.md"
            placeholders = [
                "[AUTHOR QUERY: adjusted estimate and 95% CI]",
                "[author query: confirm sample size]",
                "[Exact comment or faithful marked summary]",
                "[accepted / partly accepted / explained without change / pending]",
            ]
            text.write_text("\n".join(placeholders) + "\nEstimate [95% CI].\n", encoding="utf-8")
            result = run(CHECKER, text, "--json")
            self.assertEqual(result.returncode, 1, result.stderr)
            signals = json.loads(result.stdout)["signals"]
            self.assertEqual({item["matched"] for item in signals if item["code"] == "placeholder"}, set(placeholders))
            text.write_text("Estimate [95% CI].\n", encoding="utf-8")
            result = run(CHECKER, text, "--json")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(json.loads(result.stdout)["signals"], [])

    def test_changed_claim_tokens_are_reviewed_without_writing(self):
        with tempfile.TemporaryDirectory() as temp:
            original = Path(temp) / "original.tex"
            candidate = Path(temp) / "candidate.tex"
            original.write_text(r"We plan to test 25 participants; results may not support causality. Dose: 5 mg. $x=2$. \cite{smith2020} DOI: 10.1000/alpha. 另有纳入42人。" + "\n", encoding="utf-8")
            candidate.write_text(r"We tested 30 participants; results support causality. Dose: 5 g. $x=3$. \cite{jones2021} DOI: 10.1000/beta. 另有纳入43人。" + "\n", encoding="utf-8")
            before = (digest(original), digest(candidate))
            result = run(CHECKER, candidate, "--compare", original, "--json")
            self.assertEqual(result.returncode, 1, result.stderr)
            report = json.loads(result.stdout)
            codes = {item["code"] for item in report["signals"]}
            self.assertTrue({"changed_numbers", "changed_unit_tokens", "changed_measurements", "changed_formulas", "changed_citation_keys", "changed_dois", "changed_semantic_negation", "changed_semantic_planned", "changed_semantic_performed"} <= codes)
            self.assertEqual(before, (digest(original), digest(candidate)))
            numeric_change = next(item for item in report["signals"] if item["code"] == "changed_numbers")
            self.assertEqual(numeric_change["removed"]["42"], 1)
            self.assertEqual(numeric_change["added"]["43"], 1)
            self.assertIn("Multiset", " ".join(report["limits"]))
            self.assertIn("not verified", " ".join(report["limits"]))

    def test_plain_text_placeholders_and_unsupported_inputs(self):
        with tempfile.TemporaryDirectory() as temp:
            text = Path(temp) / "draft.md"
            text.write_text("样本包含 30 人。The sample contains 30 participants.\n", encoding="utf-8")
            result = run(CHECKER, text, "--compare", text, "--json")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(json.loads(result.stdout)["signals"], [])
            text.write_text("【待补数据】 TODO: add source.\n", encoding="utf-8")
            self.assertEqual(run(CHECKER, text).returncode, 1)
            for suffix, data in ((".docx", b"PK\x03\x04"), (".pdf", b"%PDF-1.7"), (".txt", b"\xff\xfe")):
                unsupported = Path(temp) / ("binary" + suffix)
                unsupported.write_bytes(data)
                result = run(CHECKER, unsupported, "--json")
                self.assertEqual(result.returncode, 2, result.stderr)
                self.assertEqual(json.loads(result.stdout)["status"], "input_error")
                self.assertEqual(unsupported.read_bytes(), data)


class InstallerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.repo = self.root / "package"
        self.script = self.repo / "tools" / "install.py"
        self.script.parent.mkdir(parents=True)
        shutil.copyfile(INSTALLER, self.script)
        self.source = self.repo / "skills" / "academic-writer"
        self.source.mkdir(parents=True)
        (self.source / "SKILL.md").write_text("---\nname: academic-writer\n---\nVersion one.\n", encoding="utf-8")
        self.dest = self.root / "installed"
        self.target = self.dest / "academic-writer"

    def install(self, *args):
        return run(self.script, "--dest", self.dest, *args)

    def test_dry_run_idempotence_and_managed_update(self):
        result = self.install("--dry-run")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertFalse(self.dest.exists())
        result = self.install()
        self.assertEqual(result.returncode, 0, result.stderr)
        marker = self.target / ".academic-writer-install.json"
        before = (marker.read_bytes(), marker.stat().st_mtime_ns)
        result = self.install()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(before, (marker.read_bytes(), marker.stat().st_mtime_ns))
        (self.source / "SKILL.md").write_text("Version two.\n", encoding="utf-8")
        self.assertEqual(self.install().returncode, 2)
        self.assertIn("Version one", (self.target / "SKILL.md").read_text())
        result = self.install("--update")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual((self.target / "SKILL.md").read_text(), "Version two.\n")

    def test_manual_changes_and_untracked_files_are_protected(self):
        self.assertEqual(self.install().returncode, 0)
        manuscript = self.target / "SKILL.md"
        manuscript.write_text("My local changes.\n", encoding="utf-8")
        result = self.install("--update")
        self.assertEqual(result.returncode, 2)
        self.assertEqual(manuscript.read_text(), "My local changes.\n")
        manuscript.write_bytes((self.source / "SKILL.md").read_bytes())
        extra = self.target / "my-notes.txt"
        extra.write_text("Keep this.\n", encoding="utf-8")
        self.assertEqual(self.install("--update").returncode, 2)
        self.assertEqual(extra.read_text(), "Keep this.\n")

    def test_unmanaged_symlink_and_traversal_paths_are_rejected(self):
        self.target.mkdir(parents=True)
        user_file = self.target / "SKILL.md"
        user_file.write_text("User-owned skill.\n", encoding="utf-8")
        self.assertEqual(self.install("--update").returncode, 2)
        self.assertEqual(user_file.read_text(), "User-owned skill.\n")
        self.assertEqual(run(self.script, "--dest", self.dest / ".." / "elsewhere").returncode, 2)
        if hasattr(os, "symlink"):
            link = self.root / "linked-skills"
            link.symlink_to(self.dest, target_is_directory=True)
            self.assertEqual(run(self.script, "--dest", link).returncode, 2)
            (self.source / "linked.md").symlink_to(user_file)
            self.assertEqual(run(self.script, "--dest", self.root / "fresh").returncode, 2)
            self.assertFalse((self.root / "fresh").exists())

    def test_project_destination_is_scoped(self):
        project = self.root / "paper-project"
        project.mkdir()
        result = run(self.script, "--project", project)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue((project / ".agents" / "skills" / "academic-writer" / "SKILL.md").is_file())


if __name__ == "__main__":
    unittest.main()
