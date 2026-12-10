"""Integrity and isolation tests; these do not measure scholarly writing quality."""

import csv
import hashlib
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


REPO = Path(__file__).resolve().parents[1]
CASES = REPO / "tests" / "scientific_narrative_cases"
TOOL = REPO / "tools" / "eval_cases.py"
spec = importlib.util.spec_from_file_location("eval_cases", TOOL)
evaluation = importlib.util.module_from_spec(spec)
sys.modules["eval_cases"] = evaluation
spec.loader.exec_module(evaluation)
spec = importlib.util.spec_from_file_location("narrative_package_validator", REPO / "tools" / "validate_package.py")
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)


def run(*args):
    return subprocess.run([sys.executable, str(TOOL), *map(str, args)], text=True, capture_output=True, check=False)


class EvaluationCaseTests(unittest.TestCase):
    def test_suite_paths_rubrics_and_csv_conservation(self):
        self.assertEqual(evaluation.validate_suite(CASES), [])
        cases = evaluation.load_cases(CASES)
        self.assertGreaterEqual(len(cases), 6)
        for filename in ("04-main-results.csv", "05-delay-results.csv"):
            with (CASES / "inputs" / "mobile-navigation" / filename).open() as source:
                rows = list(csv.DictReader(source))
            keys = set()
            for row in rows:
                key = (row["method"], row["scene"], row.get("delay_ms"), row["training_run"])
                self.assertNotIn(key, keys)
                keys.add(key)
                outcomes = [int(row[name]) for name in ("successes", "collisions", "timeouts")]
                self.assertTrue(all(value >= 0 for value in outcomes))
                self.assertEqual(sum(outcomes), int(row["episodes"]))

    def test_show_does_not_read_or_disclose_rubric(self):
        with tempfile.TemporaryDirectory() as temp:
            base = Path(temp) / "cases"
            shutil.copytree(CASES, base)
            (base / "rubrics.json").write_text("This evaluator-only file is deliberately invalid JSON.", encoding="utf-8")
            result = run("--cases-dir", base, "show", "mobile-navigation")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("1,500–2,200", result.stdout)
            self.assertIn("04-main-results.csv", result.stdout)
            self.assertNotIn("rubrics.json", result.stdout)
            self.assertNotIn("evaluator-only", result.stdout)
            self.assertNotEqual(run("--cases-dir", base, "review", "mobile-navigation").returncode, 0)

    def test_missing_duplicate_escaping_and_rubric_paths_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            base = Path(temp) / "cases"
            shutil.copytree(CASES, base)
            original = (base / "cases.json").read_text()
            for bad in ("inputs/missing.txt", "../rubrics.json", "rubrics.json", str(CASES / "rubrics.json")):
                data = json.loads(original)
                data["cases"][0]["input_paths"][0] = bad
                (base / "cases.json").write_text(json.dumps(data))
                self.assertTrue(evaluation.validate_suite(base), bad)
            data = json.loads(original)
            data["cases"][1]["id"] = data["cases"][0]["id"]
            (base / "cases.json").write_text(json.dumps(data))
            self.assertTrue(evaluation.validate_suite(base))
            (base / "cases.json").write_text(original)
            rubrics = json.loads((base / "rubrics.json").read_text())
            rubrics["rubrics"][0]["case_id"] = "nonexistent-case"
            (base / "rubrics.json").write_text(json.dumps(rubrics))
            self.assertTrue(evaluation.validate_suite(base))

    def test_artifact_inventory_hashes_without_scientific_assessment(self):
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "candidate.md"
            output.write_text("A deliberately unevaluated candidate.\n", encoding="utf-8")
            result = run("check", "local-polish", "--artifact", "revised_passages=" + str(output), "--artifact", "change_notes=" + str(output))
            self.assertEqual(result.returncode, 0, result.stderr)
            record = json.loads(result.stdout)
            self.assertFalse(record["scientific_quality_assessed"])
            self.assertEqual(record["artifacts"]["revised_passages"]["sha256"], hashlib.sha256(output.read_bytes()).hexdigest())
            self.assertNotIn("score", record)
            result = run("check", "local-polish", "--artifact", "revised_passages=" + str(output))
            self.assertEqual(result.returncode, 2)
            output.write_bytes(b"\xff\xfe")
            self.assertEqual(run("check", "local-polish", "--artifact", "revised_passages=" + str(output), "--artifact", "change_notes=" + str(output)).returncode, 2)


class DistributionTests(unittest.TestCase):
    def test_actual_distribution_including_archived_reports(self):
        self.assertEqual(validator.validate(REPO), [])


class PackageGraphTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.skill = self.root / "skills" / "academic-writer"
        for folder in ("agents", "references", "assets", "scripts", "profiles", "corpus"):
            (self.skill / folder).mkdir(parents=True)
        for filename in ("LICENSE", "VERSION", "README.md", "README.en.md", "THIRD_PARTY_NOTICES.md"):
            (self.root / filename).write_text("Synthetic package fixture.\n", encoding="utf-8")
        (self.skill / "SKILL.md").write_text('---\nname: academic-writer\ndescription: "A synthetic metadata fixture for narrative validation tests."\n---\n# Fixture\n[Module](references/workflow.md)\n[Profile](profiles/general.md)\n', encoding="utf-8")
        (self.skill / "agents" / "openai.yaml").write_text('interface:\n  display_name: "Academic Writer"\n  short_description: "Evidence-grounded academic prose"\n  default_prompt: "Use $academic-writer for this manuscript."\n', encoding="utf-8")
        (self.skill / "references" / "workflow.md").write_text("Read `profiles/general.md`.\n", encoding="utf-8")
        (self.skill / "profiles" / "general.md").write_text("Corpus IDs: example2020\n\n[Source](../corpus/manifest.json#example2020)\n", encoding="utf-8")
        self.record = {"id": "example2020", "title": "Synthetic parser fixture", "authors": ["Example Author"], "year": 2020, "venue": "Example", "doi": "10.1234/example", "publisher_url": "https://example.org/article", "fulltext_url": "https://example.org/text", "accessed_on": "2026-11-30", "access_scope": "full_text", "version_note": "Invented metadata for format tests only.", "source_locations": [{"locator": "Section 1", "figure": None}], "narrative_moves": ["An illustrative move."], "figure_moves": [], "transferable_lessons": ["One format example."], "limits": ["Not a real publication."]}
        self.manifest = self.skill / "corpus" / "manifest.json"
        self.write_manifest(self.record)
        # This miniature repository has no documentation tree. Keep raw tasks
        # and rubrics. Validate the linked publication archive in the full repo.
        shutil.copytree(CASES, self.root / "tests" / "scientific_narrative_cases",
                        ignore=shutil.ignore_patterns("observed"))
        self.assertEqual(validator.validate(self.root), [])

    def write_manifest(self, *records):
        self.manifest.write_text(json.dumps({"schema_version": 1, "records": records}), encoding="utf-8")

    def test_missing_module_and_inline_profile_routes_detected(self):
        (self.skill / "references" / "workflow.md").unlink()
        self.assertTrue(any("missing link" in issue for issue in validator.validate(self.root)))
        (self.skill / "references" / "workflow.md").write_text("Read `profiles/nonexistent.md`.\n")
        self.assertTrue(any("missing routed path" in issue for issue in validator.validate(self.root)))

    def test_corpus_fragments_and_plain_ids_checked(self):
        profile = self.skill / "profiles" / "general.md"
        profile.write_text("[Source](../corpus/manifest.json#unknown-source)\n")
        self.assertTrue(any("missing corpus ID" in issue for issue in validator.validate(self.root)))
        profile.write_text("Corpus IDs: unknown-source\n")
        self.assertTrue(any("missing corpus ID" in issue for issue in validator.validate(self.root)))

    def test_manifest_rejects_invalid_doi_access_and_duplicate_id(self):
        for field, value in (("doi", "https://doi.org/10.1234/example"), ("access_scope", "looked-at-something"), ("accessed_on", "2026-02-30"), ("fulltext_url", None), ("source_locations", [])):
            changed = dict(self.record, **{field: value})
            self.write_manifest(changed)
            self.assertTrue(validator.validate(self.root), field)
        self.write_manifest(self.record, self.record)
        self.assertTrue(any("duplicate ID" in issue for issue in validator.validate(self.root)))

    def test_partial_and_metadata_access_do_not_require_false_fulltext_claims(self):
        for scope in ("abstract_only", "metadata_only"):
            changed = dict(self.record, access_scope=scope, fulltext_url=None, source_locations=[])
            self.write_manifest(changed)
            self.assertEqual(validator.validate(self.root), [])
        self.write_manifest(dict(self.record, access_scope="partial_full_text"))
        self.assertEqual(validator.validate(self.root), [])


if __name__ == "__main__":
    unittest.main()
