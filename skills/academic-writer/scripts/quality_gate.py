#!/usr/bin/env python3
"""Read-only checks for the delivery edition. Report coverage, never grade a paper."""
import argparse
from pathlib import Path
import re
import sys

sys.dont_write_bytecode = True
import coordinator
import figure_review
import prose_lint
import workflow_state as ws
from paper import DIR, content, local, readings


def graphics(snapshot, manifest, entry):
    """Match literal graphic references. Flag unresolved paths, never execute TeX."""
    problems = []
    declared = {r["final"] for r in manifest["figures"] if isinstance(r["final"], str)}
    used = set()
    for name, source in snapshot["text"].items():
        if name.endswith(".tex"):
            refs = re.findall(r"\\includegraphics\*?(?:\s*\[[^]]*\])?\s*\{([^}]+)\}", source)
            if len(refs) < len(re.findall(r"\\includegraphics\b", source)):
                problems.append(name + ": unresolved graphics command")
        else:
            refs = re.findall(r"!\[[^]]*\]\(\s*<?([^>\s)]+)", source)
            if re.search(r"!\[[^]]*\]\[|<img\b", source, re.I):
                problems.append(name + ": inspect nonliteral image references")
        for ref in refs:
            candidates = {(Path(f).parent / ref).as_posix() for f in (name, entry)}
            matches = {f for f in declared if f in candidates or Path(f).with_suffix("").as_posix() in candidates}
            if len(matches) != 1:
                problems.append(name + ": unmatched or ambiguous graphic " + ref)
            used.update(matches)
    problems.extend("Unmatched final art: " + f for f in sorted(declared - used))
    return problems


def assess(root):
    state = ws.open_studio(root)
    progress = coordinator.inspect(root, state)
    pending = {k: v for k, v in progress.items() if v["status"] != "recorded"}
    entries, notebook = ws.notebook(root)
    stages = ["scope", "reading", "plan", "draft", "art", "review"]
    if state["pdf"]:
        stages.append("submission")
    needs = {k: notebook[k]["status"] for k in stages if notebook[k]["status"] != "recorded"}
    exceptions = local(root, DIR + "/exceptions.json", existing=False)
    text = prose_lint.scan(local(root, state["entry"]), exceptions if exceptions.exists() else None)
    art = figure_review.check(DIR + "/figures.json", root)
    coverage = []
    if not text["errors"]:
        snapshot = ws.snapshot(root, state["entry"])
        coverage += graphics(snapshot, art, state["entry"])
        for name in snapshot["sources"]:
            if name not in entries.get("draft", {}).get("files", {}):
                coverage.append("Track draft source: " + name)
    if state["pdf"] and state["pdf"] not in entries.get("submission", {}).get("files", {}):
        coverage.append("Track the delivered PDF in submission")
    proof = state["records"].get("proof", {})
    if art["figures"] and not state["records"].get("review", {}).get("images"):
        coverage.append("No working pages for independent visual review")
    if art["figures"] and not proof.get("images"):
        coverage.append("No page images attached for the art in the delivery edition")
    if proof and set(proof["files"]) - {state["pdf"]} != {
            Path(p).relative_to(root).as_posix() for p in art["files"]}:
        coverage.append("Refresh changed figure dependencies")
    issues = ws.issue_checks(root, state)
    routes = {}
    for k, task in progress.items():
        rec = state["records"].get(k, {})
        if task["status"] == "recorded" and "receipt" in rec:
            rc = rec["receipt"]
            routes[k] = {field: rc.get(field) for field in
                         ("backend", "provider", "requested_model", "requested_effort",
                          "reported_model", "reported_effort", "session_source")}
    unknown = [k for k, v in routes.items() if not v["reported_model"] or not v["reported_effort"]]
    reading = readings(root)
    mechanical = {"input_errors": text["errors"], "blocking": text["blocking"],
                  "signals_for_editor": text["warnings"], "source_set": text["files"],
                  "exceptions": [x for x in text["findings"] if "reason" in x],
                  "digest": text["digest"], "coverage": coverage}
    incomplete = any((pending, needs, issues, text["errors"], text["blocking"], text["warnings"],
                      art["errors"], coverage, reading["shortfall"]))
    return {
        "mechanical": mechanical, "reading": reading, "notebook_gaps": needs,
        "reading_gap": entries.get("reading", {}).get("partial"),
        "pending_or_stale": pending, "issues_to_revisit": issues,
        "editorial_reviews": {k: v["status"] for k, v in progress.items()
                              if k.startswith(("review.", "proof.")) or k in ("critic", "author")},
        "figure_records": art, "routes": routes, "model_or_effort_unreported": unknown,
        "design": (state["records"]["decision"]["decision"] if "decision" not in pending else None),
        "check_records_incomplete": incomplete,
        "limits": ("Checks recorded materials and local consistency. Native receipts are host attestations. "
                   "Null metadata is unverified. Confirm source reading, claims, decisions, actual page coverage "
                   "and aesthetic quality separately. This is never submission approval.")
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", required=True, type=Path)
    result = assess(parser.parse_args().root.resolve(strict=True))
    print(content(result), end="")
    return int(result["check_records_incomplete"])


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        print("quality_gate: " + str(exc), file=sys.stderr)
        sys.exit(2)
