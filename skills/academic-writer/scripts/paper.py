#!/usr/bin/env python3
"""Local, single-writer paper notebook. Track evidence dependencies, never grade science."""
import argparse
from datetime import date, datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import tempfile


DIR = ".academic-writer"
# Outputs owned by each stage. File paths in state are relative to the paper root.
STAGES = {
    "scope": ((), ["PROJECT.md", "VENUE_REQUIREMENTS.md"]),
    "reading": (("scope",), ["corpus.json", "WRITING_STYLE.md", "FIGURE_STYLE.md"]),
    "plan": (("reading",), ["SCIENTIFIC_POSITION.md", "PAPER_BLUEPRINT.md",
                            "CLAIM_EVIDENCE_MAP.md", "FIGURE_STORYBOARD.md", "EXPERIMENT_PLAN.md"]),
    "draft": (("plan",), []),
    "art": (("draft",), ["figures.json"]),
    "review": (("draft",), ["REVIEW.md", "figures.json"]),
    "submission": (("review", "art"), ["SUBMISSION.md"]),
}
GUIDES = {
    "PROJECT": "Active root, master, target copy, language, article type, edit scope, decisions and terms",
    "VENUE_REQUIREMENTS": "Official source, access date, edition, template, page accounting, anonymity, disclosures or unknowns",
    "WRITING_STYLE": "Example IDs and locations, reader effect, choice for this paper and exception",
    "FIGURE_STYLE": "Inspected examples, reading order, geometry, print size, type, color and counterexample",
    "SCIENTIFIC_POSITION": "Question, closest alternative, supported answer, value, strongest rival explanation, boundaries",
    "PAPER_BLUEPRINT": "Section and paragraph, reader question, intended answer, warrant, visual, handoff and space",
    "CLAIM_EVIDENCE_MAP": "Claim ID, locations, theory, implementation, evidence locator, analytical scope, support and gap",
    "FIGURE_STORYBOARD": "Figure ID, claim, question, visual task, kind, signals, source, placement, caption and status",
    "EXPERIMENT_PLAN": "Question, competing prediction, control, unit, analysis set, metric, uncertainty, decision and actual status",
    "REVIEW": "Artifact, location, issue, evidence, disposition, revision, verification, fresh language pass, unresolved work",
    "SUBMISSION": "Target copy, build and inspected pages, policy, references, anonymity, disclosure, author decisions, remaining gaps",
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def local(root, name, *, existing=True):
    require(isinstance(name, str) and name.strip() and "\\" not in name, "Expected a relative file path")
    p = Path(name)
    require(not p.is_absolute() and ".." not in p.parts and p.as_posix() == name and p.parts,
            "Use a normalized path below the paper root: " + name)
    require(not set(p.parts).intersection({".maverick", ".git", ".codex", ".gemini"}), "Foreign project or credential path")
    current = root
    for part in p.parts:
        current /= part
        require(not current.is_symlink(), "Symlink not allowed: " + name)
    if existing:
        require(current.is_file(), "Missing regular file: " + name)
    return current


def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def content(obj):
    return json.dumps(obj, ensure_ascii=False, indent=2) + "\n"


def save(path, obj):
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent, delete=False) as f:
        tmp = Path(f.name)
        f.write(content(obj))
    try:
        os.replace(tmp, path)
    finally:
        tmp.unlink(missing_ok=True)


def initialize(root):
    base = local(root, DIR, existing=False)
    files = {key + ".md": "# " + key.replace("_", " ").title() + "\n\n<!-- " + value + " -->\n"
             for key, value in GUIDES.items()}
    files.update({"corpus.json": "[]\n", "figures.json": "[]\n", "STATE.json": content(
        {"schema": 1, "workflow": "academic-writer", "revision": 0, "records": {}})})
    # An authorized CLI preflight run may already have left isolated receipts.
    if base.exists():
        require(base.is_dir() and {p.name for p in base.iterdir()} == {"dispatch"}
                and not (base / "dispatch").is_symlink() and (base / "dispatch").is_dir(),
                "Notebook exists. Use status to resume. No files replaced.")
    else:
        base.mkdir(mode=0o700)
    for name, value in files.items():
        with (base / name).open("x", encoding="utf-8") as stream:
            stream.write(value)
    return {"created": DIR, "next": "scope", "files": sorted(files)}


def read_json(root, name):
    return json.loads(local(root, DIR + "/" + name + ".json").read_text(encoding="utf-8"))


def clean(value):
    return isinstance(value, str) and value.strip() and value.strip().casefold() not in {
        "todo", "tbd", "unknown", "n/a", "pending", "待补", "待定", "未检查", "-", "?"}


def rows(root, name):
    records = read_json(root, name)
    require(isinstance(records, list), name + ".json must be an array")
    seen = set()
    for row in records:
        require(isinstance(row, dict) and clean(row.get("id")), name + " needs a stable string id")
        key = row["id"].strip().casefold()
        require(key not in seen, "Duplicate id: " + key)
        seen.add(key)
        yield row


def readings(root):
    seen = set()
    body = visual = full = cached = metadata = abstract = unattributed = 0
    for item in rows(root, "corpus"):
        prefix = item["id"] + ": "
        for key in ("title", "venue", "url", "version", "accessed", "fit", "access"):
            require(clean(item.get(key)), prefix + "missing " + key)
        date.fromisoformat(item["accessed"])
        require(isinstance(item.get("doi", ""), str), prefix + "expected a DOI string")
        require(item["url"].startswith(("https://", "http://")), prefix + "expected source URL")
        title = re.sub(r"[\W_]+", "", item["title"].casefold())
        doi = re.sub(r"^(?:https?://(?:dx\.)?doi\.org/|doi:\s*)", "",
                     item.get("doi", "").strip().casefold())
        keys = {"title/" + title, "url/" + item["url"].rstrip("/").casefold()}
        if doi:
            keys.add("doi/" + doi)
        require(not seen.intersection(keys), prefix + "duplicate work, merge versions")
        seen.update(keys)
        require(item["access"] in ("metadata", "abstract", "sections", "full"), prefix + "unknown access")
        if "origin" not in item and item["access"] in ("sections", "full"):
            unattributed += 1
            continue
        if item.get("origin") == "notes":
            cached += 1
            continue
        require(item.get("origin", "current") == "current", prefix + "unknown reading origin")
        metadata += item["access"] == "metadata"
        abstract += item["access"] == "abstract"
        if item["access"] in ("sections", "full"):
            full += item["access"] == "full"
            for key in ("locator", "move", "transfer"):
                require(clean(item.get(key)), prefix + "missing " + key)
            body += 1
            if clean(item.get("visual")):
                require(clean(item.get("figure")), prefix + "missing inspected figure locator")
                visual += 1
        else:
            require(not clean(item.get("visual")), prefix + "no visual analysis from metadata or abstract")
    return {"body_records": body, "visual_records": visual, "full_reads": full, "sections_only": body - full,
            "prior_notes": cached, "unattributed": unattributed, "metadata": metadata, "abstract": abstract, "target": "10–20",
            "shortfall": min(body, visual) < 10}


def figure_files(root, final):
    files, issues = set(), []
    for item in rows(root, "figures"):
        fid = item["id"]
        kind, synthetic = item.get("kind"), item.get("synthetic")
        require(kind in ("concept", "setup", "evidence"), fid + ": invalid kind")
        require(synthetic in ("none", "placeholder", "illustration"), fid + ": invalid synthetic status")
        require(kind != "evidence" or synthetic == "none", fid + ": no synthetic evidence")
        for key in ("source", "preview", "editable", "final"):
            if item.get(key):
                local(root, item[key])
                files.add(item[key])
        if item.get("final") and item["final"] == item.get("preview"):
            issues.append(fid + ": keep preview and final exports separate")
        if synthetic == "placeholder":
            issues.append(fid + ": Synthetic placeholder — replace")
        if synthetic == "illustration" and not clean(item.get("disclosure")):
            issues.append(fid + ": missing disclosure and policy basis")
        if kind == "concept" or (kind == "setup" and (item.get("preview") or item.get("editable") or synthetic != "none")):
            preview = item.get("preview")
            prefix = "approved " + str(preview) + " | "
            decision = item.get("approval") or ""
            approved = (preview and isinstance(decision, str) and decision.startswith(prefix) and clean(decision[len(prefix):])
                        and item.get("approval_sha256") == digest(local(root, preview)))
            if not approved:
                issues.append(fid + ": author approval absent or stale for this preview")
            if not item.get("editable"):
                issues.append(fid + ": missing editable source")
        for key in ("source", "review", "final", "render_check"):
            if not clean(item.get(key)):
                issues.append(fid + ": missing " + key)
    if final:
        require(not issues, " | ".join(issues))
    return files, issues


def check_stage(root, name, extra, partial=""):
    files = {DIR + "/" + f for f in STAGES[name][1]}
    if name in ("draft", "submission"):
        require(extra, "Track at least one actual manuscript/deliverable with --track")
        require(any(not f.startswith(DIR + "/") for f in extra), "Track the manuscript outside the notebook")
    if name == "reading":
        stats = readings(root)
        require(not stats["shortfall"] or clean(partial), "Reading shortfall. Complete study or supply --partial REASON")
    if name in ("art", "review"):
        figures, _ = figure_files(root, final=name == "art")
        files.update(figures)
    files.update(extra)
    result = {}
    for f in sorted(files):
        require(f != DIR + "/STATE.json", "Do not track the state file")
        p = local(root, f)
        require(p.stat().st_size, "Empty file: " + f)
        if f.startswith(DIR + "/") and f.endswith(".md"):
            raw = re.sub(r"<!--.*?-->", "", p.read_text(encoding="utf-8"), flags=re.S)
            require(any(clean(line) and not line.lstrip().startswith("#") for line in raw.splitlines()),
                    "Unfilled note: " + f)
        result[f] = digest(p)
    return result


def statuses(root, state):
    statuses_by_name = {}
    records = state["records"]
    for name, (parents, _) in STAGES.items():
        rec = records.get(name)
        if rec is None:
            statuses_by_name[name] = {"status": "pending"}
            continue
        issues = [p for p in parents if statuses_by_name[p]["status"] in ("pending", "stale")
                  or records[p]["revision"] != rec["parents"].get(p)]
        try:
            now = check_stage(root, name, rec["extra"], rec.get("partial"))
            issues.extend(f for f in set(now) | set(rec["files"]) if now.get(f) != rec["files"].get(f))
        except (OSError, ValueError) as e:
            issues.append(str(e))
        statuses_by_name[name] = {"status": "stale" if issues else "partial" if rec.get("partial") else "recorded",
                                  "recheck": sorted(issues), "note": rec["note"], "partial": rec.get("partial")}
    return statuses_by_name


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", type=Path, required=True, help="Existing paper root, one active edition per notebook")
    commands = ap.add_subparsers(dest="command", required=True)
    commands.add_parser("init")
    commands.add_parser("status", help="Read only, list stale and pending work")
    record = commands.add_parser("record", help="Record a pass after inspecting the actual artifacts")
    record.add_argument("stage", choices=STAGES)
    record.add_argument("--note", required=True)
    record.add_argument("--track", action="append", default=None, metavar="RELATIVE_PATH")
    record.add_argument("--partial", help="Reading only: reason the 10–20 paper study is incomplete")
    args = ap.parse_args()
    root = args.root.resolve(strict=True)
    require(root.is_dir(), "Expected a project directory")
    if args.command == "init":
        return initialize(root)
    state = read_json(root, "STATE")
    require(state["schema"] == 1 and state["workflow"] == "academic-writer", "Unknown project format")
    records = state["records"]
    status = statuses(root, state)
    if args.command == "status":
        todo = [s for s in STAGES if status[s]["status"] in ("pending", "stale")]
        try:
            art_issues = figure_files(root, False)[1]
        except (OSError, ValueError) as exc:
            art_issues = [str(exc)]
        ready = [s for s in todo if not any(p in todo for p in STAGES[s][0])]
        return {"stages": status, "next": todo[0] if todo else None, "ready_to_revisit": ready,
                "reading": readings(root), "art_issues": art_issues,
                "limits": "Recorded files and declared checks only. No scientific, approval or submission certification."}
    stage = args.stage
    require(clean(args.note), "Describe the check performed")
    require(args.partial is None or (stage == "reading" and clean(args.partial)), "Invalid partial reading reason")
    parents = STAGES[stage][0]
    for parent in parents:
        require(status[parent]["status"] in ("recorded", "partial"), "Revisit " + parent + " first")
    extra = args.track if args.track else records.get(stage, {}).get("extra", [])
    files = check_stage(root, stage, extra, args.partial)
    state["revision"] += 1
    records[stage] = {"revision": state["revision"], "date": datetime.now(timezone.utc).isoformat(),
                      "note": args.note, "partial": args.partial, "files": files, "extra": extra,
                      "parents": {p: records[p]["revision"] for p in parents}}
    save(local(root, DIR + "/STATE.json"), state)
    return {"stage": stage, "revision": state["revision"], "partial": args.partial, "tracked": sorted(files)}


if __name__ == "__main__":
    try:
        print(content(main()), end="")
    except (OSError, KeyError, ValueError, TypeError, AttributeError) as error:
        print("paper: " + str(error), file=sys.stderr)
        sys.exit(2)
