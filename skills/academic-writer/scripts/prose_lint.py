#!/usr/bin/env python3
r"""Read-only prose review of a UTF-8 TeX, Markdown or plain-text manuscript.

scan(path, decisions=None) accepts an optional dict or path to a JSON file:
{"digest":"<report digest>","exceptions":{"<finding id>":"<specific reason>"}}.
Reasons apply to one location in one snapshot, never an entire rule. The
digest binds the entry point, included filenames and bytes. Unknown IDs,
malformed and stale decisions are errors. Never executes TeX or edits files.

This is a lexical scan. Check rendered pages separately for macro expansion,
conditional content, generated labels and missed or ambiguous boundaries.
Exit 0 = no unresolved blocks (inspect warnings), 1 = blocks, 2 = input error.
"""
import argparse
from bisect import bisect_right
import hashlib
import json
from pathlib import Path
import re
import sys


MAX_BYTES = 10 * 1024 * 1024
RULES = {
    "parenthesis": "Integrate the explanation into the sentence or split it. Retain necessary notation.",
    "semicolon": "Separate the claims or express their link. Preserve scope and attribution.",
    "dash": "Rewrite the interruption as a clause or sentence. Keep true ranges and signs.",
    "engineering": "Describe the scientific distinction. Move identifiers to reproducibility notes if useful.",
    "template": "Read for information gained. Keep a transition only where it helps the reader.",
    "defensive": "Lead with the finding. Keep the specific qualification where it changes interpretation.",
}
WARNING = {"template", "defensive"}
PATTERNS = {
    "dash": re.compile(r"—+|---+|(?<!\S)--(?!\S)|\\textemdash(?![A-Za-z])"),
    "engineering": re.compile(
        r"(?<![a-z0-9_])(?:v\d+\.\d+(?:\.\d+)*(?:-rc\d*)?|(?:git +)?commit\s+[a-f0-9]{7,40}"
        r"|M\d+(?:-[A-F]|\s+Round\s+\d+|[-–]M\d+)|(?:frozen|seed)\s+\d+|(?:lane|prev\.?)\s+[a-z]\d+"
        r"|holdout\s+[a-z](?:/[a-z])+|pytest|SHA-?256\s+manifest|identical\s+commit"
        r"|[a-z0-9_-]+\.(?:jsonl?|ya?ml|py|ckpt|pth)|[a-z][a-z0-9]*(?:\\?_[a-z0-9]+)+)"
        r"(?![a-z0-9_])", re.I | re.ASCII),
    "template": re.compile(
        r"\b(?:it is (?:worth noting|important to note) that|in today's rapidly evolving"
        r"|in conclusion|plays? a pivotal role|a testament to)\b"
        r"|综上所述|綜上所述|值得注意的是|不难发现|不難發現|具有重要的?[现实現實理论理論]*意[义義]", re.I),
    "defensive": re.compile(
        r"\b(?:we (?:make no claim|do not claim|caution against)|(?:merely|only) serves? to"
        r"|passed cleanly|to be (?:clear|transparent)|out of an abundance of caution)\b"
        r"|本文[并並]?不[声聲][称稱]|需要特别强调的是|需要特別強調的是", re.I),
}

# Blank technical spans without shifting source offsets. Leave prose arguments
# (e.g. caption, title, footnote, emphasis and visible link text) in scope.
TEX_CODE = re.compile(
    r"\\(?:\$|;|\\)|%[^\n]*|\\verb\*?([^\w\s]).*?\1"
    r"|\\begin\{(verbatim\*?|lstlisting|minted|comment)\}[\s\S]*?\\end\{\2\}|\\%")
MD_CODE = re.compile(
    r"^ {0,3}(~~~+|\x60{3,})[^\n]*\n[\s\S]*?^ {0,3}\1[ \t]*$"
    r"|<!--[\s\S]*?-->|\x60+[^\x60\n]+\x60+|^ {0,3}---+[ \t]*$"
    r"|(?<=\])\((?:[^()\n]|\([^()\n]*\))*\)|\[@[^]\n]+\]", re.M)
TEX_META = re.compile(
    r"\\(?:[a-zA-Z]*cite[a-zA-Z]*|[a-zA-Z]*ref|label|url|path|includegraphics"
    r"|usepackage|documentclass|bibliography|bibliographystyle|begin|end)"
    r"\*?(?:\s*\[[^]]*\])*\s*\{[^{}]*\}|\\;")
MATH = re.compile(
    r"\$\$[\s\S]*?\$\$|\\\[[\s\S]*?\\\]|\\\([\s\S]*?\\\)|"
    r"(?<!\$)\$(?!\$)[^$]+\$(?!\$)|"
    r"\\begin\{((?:equation|align|alignat|gather|multline|flalign|eqnarray|math|displaymath)\*?)\}"
    r"[\s\S]*?\\end\{\1\}")
INCLUDE = re.compile(
    r"\\(input|include|subfile|import|subimport|includefrom|inputfrom)\b\s*"
    r"(?:\{([^{}]*)\}|([^\s{}\\]+))?")
SYMBOL = "\ufffc"


def blank(match):
    return " " * len(match.group())


def technical(match):
    return SYMBOL + " " * (len(match.group()) - 1)


def formula(match):
    # Keep prose in simple \text{...} inserts inside formulae visible.
    value = list(technical(match))
    for insert in re.finditer(r"\\text\{([^{}]*)\}", match.group()):
        value[insert.start(1):insert.end(1)] = insert[1]
    return "".join(value)


def markdown_span(match):
    # Inline code still exposes release IDs to readers. Preserve only these
    # signals. Do not examine the contents of fenced code examples.
    value = match.group()
    if value.startswith("\x60") and "\n" not in value:
        return re.sub(r"[^\w. -]", " ", value)
    return blank(match)


def shield(raw):
    visible = MATH.sub(formula, raw)
    visible = TEX_META.sub(technical, visible)
    visible = CITE.sub(technical, visible)
    visible = INTERVAL.sub(technical, visible)
    return re.sub(r"https?://[^\s<>{}()；;]+", technical, visible)


def include_paths(text, path, root, include_only, errors):
    for m in INCLUDE.finditer(text):
        name = (m[2] or m[3] or "").strip()
        try:
            if m[1] not in ("input", "include", "subfile") or not name or re.search(r"[\\#$~|]", name):
                raise ValueError("unsupported or dynamic include")
            target = Path(name)
            if target.is_absolute() or any(part.startswith(".") for part in target.parts):
                raise ValueError("unsafe include")
            if m[1] == "include" and include_only is not None and name.removesuffix(".tex") not in include_only:
                continue
            if not target.suffix:
                target = target.with_suffix(".tex")
            # TeX normally resolves relative to the build directory. Accommodate
            # sibling-relative sources, but never silently choose between two.
            choices = set()
            for folder in {root, path.parent}:
                candidate = (folder / target).resolve()
                if root not in candidate.parents or any(
                        part.startswith(".") for part in candidate.relative_to(root).parts):
                    raise ValueError("include leaves manuscript directory")
                if candidate.is_file():
                    choices.add(candidate)
            if len(choices) != 1:
                raise ValueError("missing or ambiguous include")
            yield choices.pop()
        except (OSError, ValueError, RuntimeError) as exc:
            errors.append(f"{path}: {exc} {name!r}")


def read_bytes(path):
    if not path.is_file() or path.stat().st_size > MAX_BYTES:
        raise ValueError("need a regular file of at most 10 MiB")
    return path.read_bytes()


def sources(entry, errors):
    """Yield one snapshot of each reachable source. Never invoke TeX."""
    visited = set()
    include_only = None
    total = 0
    pending = [(entry, ())]
    while pending:
        path, ancestors = pending.pop()
        if path in ancestors:
            errors.append(f"{path}: cyclic include")
            continue
        if path in visited:
            continue
        visited.add(path)
        try:
            suffix = path.suffix.lower()
            if suffix not in (".tex", ".md", ".txt"):
                raise ValueError("expected .tex, .md or .txt")
            if len(visited) > 512:
                errors.append("source count exceeds 512")
                return
            raw = read_bytes(path)
            total += len(raw)
            if total > MAX_BYTES:
                errors.append("combined input exceeds 10 MiB")
                return
            text = raw.decode("utf-8-sig")
            if "\0" in text or (path == entry and not text.strip()):
                raise ValueError("binary or empty manuscript")
            visible = text
            if suffix == ".tex":
                # Discover active source files before notation is masked.
                visible = TEX_CODE.sub(lambda m: " %" if m.group() == r"\%" else blank(m), text)
                only = re.findall(r"\\includeonly\b\s*\{([^{}]*)\}", visible)
                if only:
                    if path != entry or len(only) != 1 or re.search(r"[\\#$~|]", only[0]):
                        raise ValueError("ambiguous or dynamic includeonly")
                    include_only = {s.strip().removesuffix(".tex") for s in only[0].split(",")}
                for child in include_paths(visible, path, entry.parent, include_only, errors):
                    pending.append((child, ancestors + (path,)))
                visible = INCLUDE.sub(blank, visible)
            elif suffix == ".md":
                visible = MD_CODE.sub(markdown_span, text)
            yield path, raw, text, shield(visible)
        except (OSError, ValueError) as exc:
            errors.append(f"{path}: {exc}")


NUMBER = r"[+\-−]?(?:\d+(?:\.\d+)?|\.\d+)(?:[eE][-+−]?\d+)?\s*[%％]?"
STAT = re.compile(
    r"(?:(?:n|p|q|r|t|z|f|df|OR|HR|SD|SE|mean|均值|样本量)\s*[=:：<>≤≥]+"
    r"|(?:\d+\s*[%％]\s*)?(?:CI|confidence interval|置信区间)\s*[:：=]?)\s*"
    r"(?:" + SYMBOL + r"|" + NUMBER + r"(?:\s*(?:[,，±–]|to)\s*" + NUMBER + r")?)",
    re.I)
YEAR = re.compile(r"(?:(?:[A-Z][\w'’.-]*|[\u3400-\u9fff]{1,6})(?:\s+(?:et al\.?|(?:&|and) [A-Z][\w'’.-]*))?[,， ]+\s*)?(?:18|19|20)\d{2}[a-z]?")
CITE = re.compile(r"\[(?:\d+\s*(?:[,;，；–-]\s*\d+\s*)*)\]")
POINT = r"(?:" + NUMBER + r"|[a-zA-Z]|[−+\-]?∞)"
INTERVAL = re.compile(r"[\[(]\s*" + POINT + r"\s*[,，]\s*" + POINT + r"\s*[\])]")
REFERENCE = re.compile(
    r"(?:fig(?:ure)?|eq(?:uation)?|table|sec(?:tion)?|图|表|式)\.?[\s~]*(?:\d+[a-z]?|"
    + SYMBOL + r")(?:\s*\([a-z]\))?", re.I)


def protected(content):
    """Only exempt groups that consist entirely of recognized notation."""
    s = " ".join(content.split())
    if re.fullmatch(r"[a-zA-Z](?:\s*[-–]\s*[a-zA-Z])?|\d+[a-z]?|[a-zA-Z](?:,\s*[a-zA-Z])+"
                    r"|(?:[a-z0-9-]*[A-Z]){2,}[a-z0-9-]*|mm|cm|kg|ms|Hz|kHz|dB|ppm|%|°C", s):
        return True
    if re.fullmatch(NUMBER + r"\s*±\s*" + NUMBER, s):
        return True
    segments = re.split(r"[;；]", s)
    return all(part.strip() and (
        re.fullmatch(SYMBOL + r"(?:[\s,，~]*" + SYMBOL + r")*", part.strip())
        or REFERENCE.fullmatch(part.strip()) or YEAR.fullmatch(part.strip()) or STAT.fullmatch(part.strip())
    ) for part in segments)


def issues(visible):
    for name, pattern in PATTERNS.items():
        for match in pattern.finditer(visible):
            yield name, match.start()
    stack = []
    exempt = set()
    for match in re.finditer(r"[()（）]", visible):
        index = match.start()
        if match.group() in "(（":
            stack.append(index)
        elif stack:
            opening = stack.pop()
            if index - opening <= 400 and protected(visible[opening + 1:index]):
                exempt.update(range(opening, index))
            else:
                yield "parenthesis", opening
        else:
            yield "parenthesis", index
    for opening in stack:
        yield "parenthesis", opening
    for match in re.finditer("[;；]", visible):
        if match.start() not in exempt:
            yield "semicolon", match.start()


def apply_decisions(decisions, digest, findings):
    if isinstance(decisions, (str, Path)):
        decisions = json.loads(read_bytes(Path(decisions)).decode("utf-8-sig"))
    if not isinstance(decisions, dict) or decisions.get("digest") != digest:
        raise ValueError("missing or stale exception digest")
    exceptions = decisions.get("exceptions")
    if not isinstance(exceptions, dict) or set(decisions) != {"digest", "exceptions"}:
        raise ValueError("expected digest and exceptions object")
    ids = {item["id"]: item for item in findings}
    for key, reason in exceptions.items():
        if key not in ids or not isinstance(reason, str) or not reason.strip():
            raise ValueError("each exception needs a current finding id and a specific reason")
    for key, reason in exceptions.items():
        ids[key]["reason"] = reason.strip()


def scan(path, decisions=None):
    """Return findings, absolute files, errors, digest and unresolved counts."""
    files, findings, errors, hashes = [], [], [], []
    entry = Path(path).expanduser().resolve()
    for filename, raw, original, visible in sources(entry, errors):
        files.append(str(filename))
        name = filename.relative_to(entry.parent).as_posix()
        hashes.append((name, hashlib.sha256(raw).hexdigest()))
        starts = [0] + [m.end() for m in re.finditer("\n", original)]
        for rule, index in sorted(issues(visible), key=lambda pair: pair[1]):
            line = bisect_right(starts, index)
            col = index - starts[line-1] + 1
            excerpt = original[max(starts[line-1], index-75):index+105].split("\n")[0]
            identity = json.dumps([name, line, col, rule, excerpt])
            findings.append({
                "file": str(filename), "line": line, "column": col, "excerpt": excerpt,
                "id": hashlib.sha256(identity.encode()).hexdigest()[:20],
                "rule": rule, "severity": "warning" if rule in WARNING else "block",
                "handling": RULES[rule],
            })
    digest = hashlib.sha256(json.dumps([entry.name, sorted(hashes)]).encode()).hexdigest()
    if decisions is not None:
        try:
            apply_decisions(decisions, digest, findings)
        except (ValueError, OSError, RecursionError) as exc:
            errors.append(f"invalid decisions: {exc}")
    return {
        "files": files, "findings": findings, "digest": digest, "errors": errors,
        "blocking": sum(item["severity"] == "block" and "reason" not in item for item in findings),
        "warnings": sum(item["severity"] == "warning" and "reason" not in item for item in findings),
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("path", type=Path)
    parser.add_argument("--decisions", type=Path, help="reviewed exception JSON for this exact snapshot")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    report = scan(args.path, args.decisions)
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        for error in report["errors"]:
            print(error, file=sys.stderr)
        for item in report["findings"]:
            print("{file}:{line}:{column} [{rule} {id}] {excerpt}".format(**item))
            print("  " + ("Retained: " + item["reason"] if "reason" in item else item["handling"]))
        print(f"{len(report['files'])} files, {report['blocking']} blocks, {report['warnings']} warnings, "
              f"{len(report['errors'])} input errors. Digest {report['digest']}")
    return 2 if report["errors"] else int(bool(report["blocking"]))


if __name__ == "__main__":
    sys.exit(main())
