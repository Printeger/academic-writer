"""Single-writer studio state. Preserve reviewed editions while the Editor revises."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import sys

sys.dont_write_bytecode = True
from paper import DIR, STAGES, clean, digest, local, read_json, require, save, statuses


def fingerprint(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True).encode()).hexdigest()


def now():
    return datetime.now(timezone.utc).isoformat()


def identifier(name):
    require(isinstance(name, str) and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,79}", name),
            "Use a stable ID with letters, digits, hyphens or underscores")
    return name


def read_text(root, name):
    value = local(root, name).read_text(encoding="utf-8-sig")
    require(bool(value.strip()) and "\x00" not in value, "Expected nonempty UTF-8 material: " + name)
    return value


def open_studio(root):
    state = read_json(root, "STUDIO")
    require(state["schema"] == 1 and state["workflow"] == "academic-writer", "Unexpected studio format")
    return state


def commit(root, state):
    filename = local(root, DIR + "/STUDIO.json", existing=False)
    if filename.exists():
        require(open_studio(root)["revision"] == state["revision"], "Another writer changed the studio. Reload.")
    else:
        require(state["revision"] == 0, "Studio file disappeared")
    state["revision"] += 1
    save(filename, state)


def start(root, entry, gemini, codex, evidence=(), voice=None, pdf=None):
    require(read_json(root, "STATE")["workflow"] == "academic-writer", "Initialize paper.py first")
    require(not local(root, DIR + "/STUDIO.json", existing=False).exists(), "Use status to resume")
    for path in (entry, pdf, voice, *evidence):
        if path:
            local(root, path, existing=False)
            require(not path.startswith(DIR + "/"), "Keep manuscript inputs outside notebook")
    require(Path(entry).suffix.lower() in {".tex", ".md", ".txt"}, "Expected a text entry file")
    require(clean(gemini) and clean(codex), "Specify both exact model names after preflight")
    return dict(schema=1, workflow="academic-writer", revision=0, entry=entry, pdf=pdf,
                models=dict(gemini=gemini, codex=codex), evidence=list(evidence), voice=voice,
                chapters={}, records={}, sessions={}, issues={}, history=[])


def notebook(root):
    state = read_json(root, "STATE")
    return state["records"], statuses(root, state)


def documents(root, *stages):
    return {name: read_text(root, DIR + "/" + name)
            for stage in stages for name in STAGES[stage][1]}


def reading_text(root, entry, texts):
    """Interleave literal TeX inputs at their call sites in the frozen edition."""
    import prose_lint as lint
    if not entry.lower().endswith(".tex"):
        return texts[entry]
    base = (root / entry).parent
    only = re.search(r"\\includeonly\s*\{([^{}]*)\}", lint.TEX_CODE.sub(lint.blank, texts[entry]))
    include_only = {s.strip().removesuffix(".tex") for s in only[1].split(",")} if only else None
    pieces = []
    budget = 0

    def add(piece):
        nonlocal budget
        budget += len(piece) + 1
        require(budget < 12 * 1024 * 1024, "Expansion too large. Provide an assembled reading copy.")
        pieces.append(piece)

    def expand(name, stack):
        require(name not in stack and len(stack) < 128, "Recursive or deeply nested manuscript")
        raw = texts[name]
        start = 0
        for match in lint.INCLUDE.finditer(lint.TEX_CODE.sub(lint.blank, raw)):
            add(raw[start:match.start()])
            errors = []
            for child in lint.include_paths(match.group(), root / name, base, include_only, errors):
                expand(child.relative_to(root).as_posix(), stack + [name])
            require(not errors, str(errors))
            start = match.end()
        add(raw[start:])

    expand(entry, [])
    return "\n".join(pieces)


def snapshot(root, entry):
    """Read the active text set. Do not send raw revision history to blind readers."""
    from prose_lint import scan
    path = local(root, entry)
    report = scan(path)
    require(not report["errors"], "Incomplete source scan: " + str(report["errors"]))
    names = [Path(p).relative_to(root).as_posix() for p in report["files"]]
    require(entry in names, "Missing active entry")
    result = {}
    for name in dict.fromkeys([entry, *names]):
        require(not name.startswith(DIR + "/"), "Notebook is not manuscript text")
        text = local(root, name).read_text(encoding="utf-8-sig")
        if name.lower().endswith(".tex"):
            text = re.sub(r"(?<!\\)%[^\n]*", "", text)
            text = re.sub(r"\\begin\{comment\}.*?\\end\{comment\}", "", text, flags=re.S)
        text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
        result[name] = text.strip()
    require(any(result.values()), "Empty manuscript")
    return {"text": result, "reading": reading_text(root, entry, result),
            "sources": {f: digest(local(root, f)) for f in result}}


def change_issue(root, state, key, action, detail, files=(), kind=None):
    """Each disposition requires an evidentiary reason. Same facts cannot reopen a closed issue."""
    identifier(key)
    require(clean(detail), "Supply a located observation, remedy or verified outcome")
    prev = state["issues"].get(key)
    paths = list(files) or (list(prev["files"]) if prev else [])
    require(paths, "Track the relevant evidence or passage")
    hashes = {name: digest(local(root, name)) for name in paths}
    kind = kind or (prev and prev["kind"])
    allowed = {"error": {"fixed"}, "gap": {"fixed", "scoped"},
               "alternative": {"fixed", "scoped", "rejected"}, "preference": {"fixed", "rejected"}}
    require(kind in allowed, "Expected error, gap, alternative or preference")
    if prev:
        require(kind == prev["kind"], "Do not silently reclassify an objection")
    if action == "reverified":
        require(prev and prev["status"] != "open" and prev["files"] != hashes
                and set(prev["files"]) == set(hashes), "Reverify only changed, previously closed evidence")
        action = prev["status"]
    elif action == "open":
        require(not prev or (prev["status"] != "open" and prev["files"] != hashes and set(prev["files"]) == set(hashes)),
                "No changed evidence. Reuse the existing disposition or address the root cause.")
    else:
        require(prev and prev["status"] == "open" and action in allowed[kind], "Invalid disposition")
        require(set(prev["files"]) <= set(hashes), "Keep the original evidence under review")
        if action in {"fixed", "scoped"}:
            require(any(hashes[name] != old for name, old in prev["files"].items()),
                    "No change to tracked evidence or text. Track the affected passage on opening.")
    state["issues"][key] = {"status": action, "kind": kind, "detail": detail,
                            "files": hashes, "date": now(), "history": (
                                prev["history"] + [{k: v for k, v in prev.items() if k != "history"}]
                                if prev else [])}


def issue_checks(root, state):
    pending = {}
    for key, issue in state["issues"].items():
        if issue["status"] == "open":
            pending[key] = issue["kind"]
        else:
            for filename, old in issue["files"].items():
                try:
                    if digest(local(root, filename)) == old:
                        continue
                except (OSError, ValueError):
                    pass
                pending[key] = "recheck changed " + filename
                break
    return pending
