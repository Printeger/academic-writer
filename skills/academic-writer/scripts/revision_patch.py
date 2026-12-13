"""Produce a new source tree, patch and side-by-side record. Compile only inspected TeX with --trusted-tex."""
import argparse
from collections import Counter, defaultdict
import difflib
from hashlib import sha256
import html
from pathlib import Path
import re
import shutil
import tempfile

from author_calls import load, save
from revise import freeze
from word_review import equations, render
from manuscript_check import TEX_CITE, MATH, check_file

STRUCTURE = re.compile(r"\\(?:eqref|[cpvC]?ref|autoref|label|input|include|begin|end|url|includegraphics)\*?(?:\[[^]]*\])?\s*\{[^{}]+\}")
DANGEROUS = re.compile(r"\\(?:write\d*|openout|read|catcode|immediate|directlua|usepackage|newcommand|csname)\b")
SKIP = {".git", ".svn", "__pycache__", ".env", ".academic-writer", "build"}


def resolve_edits(paper, drafts, overrides):
    needed = {key for key, row in paper["targets"].items() if row["action"] not in ("KEEP", "MOVE")}
    if set(drafts) != needed or not overrides.keys() <= needed:
        raise ValueError("Drafts or corrections outside the agreed scope")
    edits = dict(drafts, **overrides)
    for key, text in edits.items():
        if not isinstance(text, str) or not text.strip():
            raise ValueError("Empty revision " + key)
    return edits


def protected(text):
    # A TeX control word ends at whitespace. Joining it to a following letter
    # would incorrectly treat a changed macro as a line wrap.
    tokens = [m.group() for pattern in (STRUCTURE, TEX_CITE, MATH, DANGEROUS)
              for m in pattern.finditer(text)]
    tokens.extend(equations(text))
    def normalize(token):
        token = re.sub(r"(\\[a-zA-Z]+)\s+(?=[a-zA-Z])", r"\1"+"\x00", token)
        return re.sub(r"\s+", "", token)
    return Counter(normalize(value) for value in tokens)


def apply(root, paper, edits, moves, output, *, reasons=None, entry=None, clean_only=False):
    """All coordinates refer to the original source, including MOVE destinations."""
    root, output = Path(root).resolve(), Path(output).resolve()
    if output.exists() or output.is_relative_to(root):
        raise ValueError("Choose a new destination outside the source")
    targets = paper["targets"]
    resolve_edits(paper, edits, {})
    if {k for k, v in targets.items() if v["action"] == "MOVE"} != set(moves):
        raise ValueError("Specify exactly one destination for each MOVE")
    operations = defaultdict(list)
    for key, row in targets.items():
        kind, name = row["action"], row["file"]
        if kind == "KEEP":
            continue
        before = row["original"]
        if kind == "MOVE":
            anchor = targets[moves[key]]
            if anchor["action"] != "KEEP":
                raise ValueError("MOVE before a fixed KEEP anchor")
            at = anchor["start"] - 1
            operations[anchor["file"]].append((at, at, before))
            after = ""
        else:
            after = edits[key]
            if kind == "INSERT":
                before = ""
            if name.endswith(".tex") and protected(before) != protected(after):
                raise ValueError("Reconcile citations, math or structural commands in " + key)
        start = row["start"] - 1
        operations[name].append((start, start if kind == "INSERT" else row["end"], after))

    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output.parent) as folder:
        temp = Path(folder)
        dest = temp / "manuscript"
        def ignore(directory, names):
            if any((Path(directory)/name).is_symlink() for name in names if name not in SKIP):
                raise ValueError("Use a self-contained source without symlinks")
            return SKIP.intersection(names)
        shutil.copytree(root, dest, ignore=ignore)
        report, patch = {}, []
        page = ['<!doctype html><meta charset="utf-8"><title>Manuscript revision</title>',
                '<style>body{margin:3%;font:17px/1.5 Georgia}article{display:grid;grid-template-columns:1fr 1fr;gap:3%}div{white-space:pre-wrap;overflow-wrap:anywhere;min-width:0}h2{font:600 16px system-ui;border-top:1px solid #aaa;padding-top:1em}</style>',
                '<h1>Original and revised passages</h1>']
        for key, row in targets.items():
            after = edits.get(key, row["original"])
            title = f'{row["file"]} lines {row["start"]}–{row["end"]} · {key} · {row["action"]}'
            if key in moves:
                title += " before " + moves[key]
            old = row["original"] if row["action"] != "INSERT" else ""
            page.append(f'<h2>{html.escape(title)}</h2><article><div>{html.escape(old)}</div>'
                        f'<div>{html.escape(after)}</div></article>')
        def assemble(name, ops, escape=False):
            raw = (root/name).read_bytes()
            lines = raw.decode("utf8").splitlines(keepends=True)
            newline = "\r\n" if b"\r\n" in raw else "\n"
            revised = [html.escape(v) for v in lines] if escape else lines.copy()
            for start, end, value in sorted(ops, reverse=True):
                block = []
                if value:
                    terminator = newline if end < len(lines) or lines[-1].endswith("\n") else ""
                    block = [newline.join(value.splitlines()) + terminator]
                revised[start:end] = block
            return "".join(revised).encode("utf8")

        for name, ops in operations.items():
            path = dest / name
            raw = path.read_bytes()
            lines = raw.decode("utf8").splitlines(keepends=True)
            updated = assemble(name,ops)
            if raw == updated:
                continue
            path.write_bytes(updated)
            delta = difflib.unified_diff(lines, updated.decode("utf8").splitlines(keepends=True),
                                         fromfile="a/"+name, tofile="b/"+name)
            for line in delta:
                patch.append(line if line.endswith("\n") else line+"\n\\ No newline at end of file\n")
            report[name] = dict(before=sha256(raw).hexdigest(), after=sha256(updated).hexdigest(),
                                signals=check_file(path, root/name)["signals"])
        if not report:
            raise ValueError("No changes. Keep the original edition.")
        save(temp/"changes.json", dict(files=report, moves=moves, revised=edits))
        (temp/"changes.patch").write_text("".join(patch), encoding="utf8")
        (temp/"comparison.html").write_text("\n".join(page), encoding="utf8")
        if not clean_only:
            render(temp,paper,edits,moves,assemble,reasons or {},entry)
        temp.rename(output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("spec", type=Path)
    parser.add_argument("edition", type=Path, nargs="?")
    parser.add_argument("output", type=Path)
    parser.add_argument("--local", action="store_true",
                        help="Use a complete local replacement map without role records")
    parser.add_argument("--edits", type=Path, help="Explicit local corrections to the handoff")
    parser.add_argument("--reasons", type=Path, help="Local JSON mapping of target IDs to editorial reasons")
    parser.add_argument("--entry", help="Main TeX filename if ambiguous")
    parser.add_argument("--clean-only", action="store_true", help="Omit the review edition on explicit request")
    parser.add_argument("--trusted-tex", action="store_true", help="Build PDFs from inspected TeX with shell escape disabled")
    parser.add_argument("--engine", choices=["pdflatex","xelatex","lualatex"], default="pdflatex")
    args = parser.parse_args()
    spec = load(args.spec)
    paper = freeze(args.root, spec)
    def deliver(edits):
        reasons = load(args.reasons) if args.reasons else spec.get("reasons", {})
        apply(args.root, paper, edits, spec.get("moves", {}), args.output,
              reasons=reasons, entry=args.entry, clean_only=args.clean_only)
        if args.trusted_tex:
            from review_pdf import build
            build(args.output, args.clean_only, args.entry, args.engine)

    if args.local:
        if args.edition or not args.edits:
            parser.error("Use ROOT SPEC OUTPUT --local --edits FILE without a run directory")
        deliver(load(args.edits))
        return
    if not args.edition or not (args.edition/"handoff.json").is_file():
        parser.error("Complete the writing handoff or use ROOT SPEC OUTPUT --local --edits FILE")
    if args.output.resolve().is_relative_to(args.edition.resolve()):
        parser.error("Keep output outside the run")
    if paper != load(args.edition/"edition.json"):
        parser.error("Source or scope changed. Use the correct original.")
    text = load(args.edition/"handoff.json")["revised"]
    revised = resolve_edits(paper, text, load(args.edits) if args.edits else {})
    deliver(revised)


if __name__ == "__main__":
    main()
