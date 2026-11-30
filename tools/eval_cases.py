#!/usr/bin/env python3
"""Expose synthetic writing tasks separately from independent-review questions.

Standard library only. This tool inventories inputs and artifacts; it does not
run a model, grade scientific quality, or certify a manuscript.
"""

import argparse
import hashlib
import json
from pathlib import Path
import re
import sys


DEFAULT_CASES = Path(__file__).resolve().parents[1] / "tests" / "scientific_narrative_cases"
CASE_ID = re.compile(r"[a-z][a-z0-9-]+\Z")
ROLE = re.compile(r"[a-z][a-z_]+\Z")


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def safe_path(base, value):
    """Resolve a fixture path without allowing absolute, traversal, or symlink inputs."""
    if not isinstance(value, str) or not value:
        raise ValueError("Fixture path must be a nonempty string")
    relative = Path(value)
    if relative.is_absolute() or ".." in relative.parts or relative.parts[0] != "inputs":
        raise ValueError("Fixture path must stay under inputs/: " + value)
    destination = base / relative
    if any(part.is_symlink() for part in [destination, *destination.parents] if part != base.parent):
        raise ValueError("Fixture symlinks are not supported: " + value)
    if not destination.is_file() or base.resolve() not in destination.resolve().parents:
        raise ValueError("Missing or escaping fixture path: " + value)
    return destination


def load_cases(base):
    data = read_json(base / "cases.json")
    if not isinstance(data, dict) or data.get("schema_version") != 1:
        raise ValueError("Unsupported cases schema_version")
    cases = data.get("cases")
    if not isinstance(cases, list) or not cases:
        raise ValueError("cases must be a nonempty list")
    index = {}
    for case in cases:
        if not isinstance(case, dict) or not CASE_ID.fullmatch(str(case.get("id", ""))):
            raise ValueError("Invalid case ID")
        if case["id"] in index:
            raise ValueError("Duplicate case ID: " + case["id"])
        index[case["id"]] = case
    return index


def validate_suite(base):
    """Check fixture integrity, not whether a model can satisfy the rubrics."""
    errors = []
    try:
        cases = load_cases(base)
        schema = read_json(base / "schema.json")
        rubric_data = read_json(base / "rubrics.json")
        if schema.get("properties", {}).get("schema_version", {}).get("const") != 1:
            errors.append("Case schema.json must describe schema_version 1")
        if len(cases) < 6:
            errors.append("At least six synthetic narrative cases are required")
        provenance = read_json(base / "cases.json").get("provenance", "")
        if not isinstance(provenance, str) or len(provenance) < 20:
            errors.append("Case suite must declare provenance")
        if rubric_data.get("schema_version") != 1:
            errors.append("Unsupported rubrics schema_version")
        rubrics = rubric_data.get("rubrics")
        if not isinstance(rubrics, list):
            raise ValueError("rubrics must be a list")
        rubric_ids = [rubric.get("case_id") for rubric in rubrics if isinstance(rubric, dict)]
        if len(rubric_ids) != len(set(rubric_ids)) or set(rubric_ids) != set(cases):
            errors.append("Rubric case IDs must match case IDs exactly once")
        for rubric in rubrics:
            if not isinstance(rubric, dict):
                errors.append("Invalid rubric record")
                continue
            questions = rubric.get("questions")
            if not isinstance(questions, list) or not questions:
                errors.append("Every rubric needs independent-review questions")
                continue
            question_ids = []
            for question in questions:
                if not isinstance(question, dict) or not ROLE.fullmatch(str(question.get("id", ""))):
                    errors.append("Invalid rubric question ID")
                    continue
                question_ids.append(question["id"])
                if question.get("priority") not in {"critical", "major", "minor"} or not isinstance(question.get("question"), str):
                    errors.append("Invalid rubric question content")
            if len(question_ids) != len(set(question_ids)):
                errors.append("Duplicate question ID in rubric: " + str(rubric.get("case_id")))
        expected_keys = {"id", "title", "task_path", "input_paths", "expected_artifacts"}
        for cid, case in cases.items():
            if set(case) != expected_keys:
                errors.append(cid + ": unexpected or missing case fields")
            if not isinstance(case.get("title"), str) or len(case.get("title", "")) < 5:
                errors.append(cid + ": missing useful title")
            inputs = case.get("input_paths")
            roles = case.get("expected_artifacts")
            if not isinstance(inputs, list) or not inputs or not all(isinstance(x, str) for x in inputs):
                errors.append(cid + ": input_paths must be a nonempty string list")
                continue
            if len(inputs) != len(set(inputs)):
                errors.append(cid + ": duplicate input path")
            if not isinstance(roles, list) or not roles or not all(isinstance(x, str) and ROLE.fullmatch(x) for x in roles):
                errors.append(cid + ": invalid expected artifact roles")
            elif len(roles) != len(set(roles)):
                errors.append(cid + ": duplicate expected artifact role")
            for value in [case.get("task_path"), *inputs]:
                try:
                    path = safe_path(base, value)
                    if path.suffix not in {".md", ".txt", ".csv", ".json"}:
                        errors.append(cid + ": unsupported fixture format")
                    path.read_text(encoding="utf-8")
                except (ValueError, OSError, UnicodeError) as exc:
                    errors.append(cid + ": " + str(exc))
            task_path = case.get("task_path", "")
            if not isinstance(task_path, str) or not task_path.endswith("/TASK.md"):
                errors.append(cid + ": task_path must name TASK.md")
    except (ValueError, OSError, UnicodeError, TypeError, AttributeError) as exc:
        errors.append("Narrative cases: " + str(exc))
    return errors


def artifact_inventory(case, artifacts):
    """Only verify explicit artifact presence and fingerprint, never paper quality."""
    inventory = {}
    for item in artifacts:
        role, separator, raw_path = item.partition("=")
        if not separator or role not in case["expected_artifacts"] or role in inventory:
            raise ValueError("Use each expected artifact role once: ROLE=PATH")
        path = Path(raw_path).expanduser().resolve()
        if not path.is_file() or path.suffix.lower() not in {".md", ".txt", ".tex"}:
            raise ValueError("Artifact must be an existing UTF-8 .md, .txt, or .tex file")
        payload = path.read_bytes()
        contents = payload.decode("utf-8")
        if not contents.strip():
            raise ValueError("Artifact is empty: " + role)
        inventory[role] = {"path": str(path), "sha256": hashlib.sha256(payload).hexdigest(), "bytes": len(payload)}
    missing = set(case["expected_artifacts"]) - set(inventory)
    if missing:
        raise ValueError("Missing artifact roles: " + ", ".join(sorted(missing)))
    return {"case_id": case["id"], "status": "artifacts_inventoried", "scientific_quality_assessed": False, "artifacts": inventory}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cases-dir", type=Path, default=DEFAULT_CASES)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("list", help="List neutral case IDs and titles")
    for name in ("show", "review", "check"):
        command = commands.add_parser(name)
        command.add_argument("case")
        if name == "check":
            command.add_argument("--artifact", action="append", required=True, metavar="ROLE=PATH")
    args = parser.parse_args(argv)
    try:
        cases = load_cases(args.cases_dir)
        if args.command == "list":
            for case in cases.values():
                print(case["id"] + "\t" + case["title"])
            return 0
        if args.case not in cases:
            raise ValueError("Unknown case: " + args.case)
        case = cases[args.case]
        if args.command == "show":
            # Deliberately do not open rubrics.json or any evaluator instructions.
            task = safe_path(args.cases_dir, case["task_path"]).read_text(encoding="utf-8")
            inputs = [str(safe_path(args.cases_dir, path).resolve()) for path in case["input_paths"]]
            print(task.rstrip() + "\n\nInput material paths:\n" + "\n".join(inputs))
        elif args.command == "review":
            rubrics = read_json(args.cases_dir / "rubrics.json")
            matches = [item for item in rubrics["rubrics"] if item["case_id"] == args.case]
            if len(matches) != 1:
                raise ValueError("Missing or duplicate independent-review rubric")
            print(json.dumps({"assessment_notice": rubrics["assessment_notice"], "answer_options": rubrics["answer_options"], **matches[0]}, ensure_ascii=False, indent=2))
        else:
            print(json.dumps(artifact_inventory(case, args.artifact), ensure_ascii=False, indent=2))
        return 0
    except (OSError, UnicodeError, ValueError, KeyError, TypeError) as exc:
        print("ERROR: " + str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
