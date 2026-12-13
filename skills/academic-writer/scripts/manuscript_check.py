#!/usr/bin/env python3
"""Read-only, offline signals for academic manuscript review (Python 3.9+).

This is a lexical check, not a semantic, statistical, citation or AI-authorship
validator. Exit codes: 0 no signals, 1 review signals, 2 input error.
"""

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import sys


SUPPORTED = {".md", ".txt", ".tex"}
MAX_BYTES = 10 * 1024 * 1024
LIMITS = [
    "Signals are limited lexical heuristics, not proof of an error or validation of meaning, statistics, or authorship.",
    "Multiset counts alone miss swapped values. Clause comparisons flag possible reassignment of numbers. Rephrasing can trigger them. Meaning, attribution and scientific equivalence require reading the passages.",
    "Citation keys and DOI strings are extracted only; existence, metadata, retraction status, and support for a claim are not verified.",
    "Formula comparison checks text, not mathematical equivalence. TeX macros, comments, code, and complex citation syntax may produce misses or false positives.",
    "Unit detection is limited to known symbols next to values or inside parenthesized/bracketed labels; free-form unit descriptions may be missed.",
    "A zero exit code means no configured signals were found; it does not certify the manuscript. No AI probability is calculated.",
]
PLACEHOLDER = re.compile(
    r"\b(?:TODO|TBD|FIXME)\b|"
    r"\[(?:citation needed|reference needed|insert\b[^\]\n]*|"
    r"author\s+query\s*[:：][^\]\n]*|"
    r"exact\s+comment\s+or\s+faithful\s+marked\s+summary|"
    r"accepted\s*/\s*partly\s+accepted\s*/\s*explained\s+without\s+change\s*/\s*pending|"
    r"待补[^\]\n]*|待核[^\]\n]*)\]|"
    r"【(?:待补|待核|待确认)[^】\n]*】|"
    r"待补充|待核实|待确认|引用待补|数据待补",
    re.IGNORECASE,
)
DOI = re.compile(r"\b10\.\d{4,9}/[^\s<>\"'{}]+", re.IGNORECASE)
TEX_CITE = re.compile(
    r"\\(?:cite[a-zA-Z]*|[a-zA-Z]*cite)\*?(?:\s*\[[^\]]*\])*\s*\{([^}]+)\}"
)
PANDOC_CITE = re.compile(r"(?<![\w@])@([A-Za-z][\w:.+/-]*)")
NUMBER_ATOM = r"[-+−]?(?:\d+(?:,\d{3})*(?:\.\d+)?|\.\d+)(?:[eE][-+]?\d+)?"
# Chinese prose commonly has no spaces around a quantity (e.g. 纳入30人).
# Exclude Latin identifier prefixes while allowing adjacent CJK characters.
NUMBER = re.compile(r"(?<![A-Za-z0-9_.])" + NUMBER_ATOM + r"(?![\d_])")
UNITS = (
    r"percentage\s+points?|个百分点|mmHg|mmol/L|mol/L|mg/dL|m/s|kg/m3|"
    r"kHz|MHz|GHz|Hz|kPa|MPa|Pa|mL|µL|μL|L|km|cm|mm|µm|μm|nm|m|"
    r"kg|mg|µg|μg|ng|g|ms|µs|μs|ns|s|min|h|days?|hours?|years?|"
    r"°C|°F|K|kW|mW|W|kJ|J|mV|µV|μV|V|mA|µA|μA|A|dB|%|％|"
    r"人|例|个|年|月|天|小时|秒"
)
MEASUREMENT = re.compile(
    r"(?<![A-Za-z0-9_.])(" + NUMBER_ATOM + r")\s*(" + UNITS + r")(?![A-Za-z])",
    re.IGNORECASE,
)
UNIT_LABEL = re.compile(r"[\[(]\s*(" + UNITS + r")\s*[\])]", re.IGNORECASE)
MATH = re.compile(
    r"\$\$[\s\S]*?\$\$|\\\[[\s\S]*?\\\]|\\\([\s\S]*?\\\)|"
    r"(?<![\\$])\$(?!\$)[^$]+?(?<!\\)\$(?!\$)|"
    r"\\begin\{(?:equation\*?|align\*?|gather\*?|multline\*?)\}[\s\S]*?"
    r"\\end\{(?:equation\*?|align\*?|gather\*?|multline\*?)\}"
)
SEMANTIC_PATTERNS = {
    "negation": r"\b(?:no|not|never|without|neither|nor|non-significant|nonsignificant|failed\s+to)\b|未见|未发现|未达到|未能|未完成|无显著|无差异|无变化|不显著|不支持|不确定|不能",
    "causality_or_certainty": r"\b(?:caus(?:e[sd]?|ing|al|ality)|prov(?:e[sd]?|ing)|confirm(?:s|ed)?|establish(?:es|ed)?)\b|导致|引起|因果|证明|证实",
    "uncertainty": r"\b(?:may|might|could|possibly|potentially|suggest(?:s|ed)?|exploratory)\b|可能|提示|探索性",
    "planned": r"\b(?:plan(?:s|ned|ning)?|will|intend(?:s|ed)?|propos(?:e[sd]?|ing))\b|计划|拟开展|拟采用|将进行|将开展|预计",
    "performed": r"\b(?:measured|collected|conducted|performed|tested|completed)\b|已完成|已开展|已实施|已测量|已收集|进行了|测量了",
}
SEMANTIC = {key: re.compile(value, re.IGNORECASE) for key, value in SEMANTIC_PATTERNS.items()}
STRONG_CLAIM = re.compile(
    r"\b(?:prove[sd]?|guarantee[sd]?|always|never|definitively|no\s+effect|no\s+difference)\b|"
    r"证明|彻底消除|完全解决|毫无影响|无差异",
    re.IGNORECASE,
)


def read_text(path):
    path = Path(path).expanduser()
    if path.suffix.lower() not in SUPPORTED:
        raise ValueError("Unsupported format: use UTF-8 .md, .txt, or .tex. DOCX/PDF must be explicitly exported to text first.")
    if not path.is_file():
        raise ValueError("Input is not a readable regular file: " + str(path))
    if path.stat().st_size > MAX_BYTES:
        raise ValueError("Input exceeds the 10 MiB text limit: " + str(path))
    raw = path.read_bytes()
    try:
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError as exc:
        raise ValueError("Input must be UTF-8: " + str(path)) from exc
    if "\x00" in text:
        raise ValueError("Input contains NUL bytes and is not supported plain text: " + str(path))
    return path, text, hashlib.sha256(raw).hexdigest()


def clean_doi(value):
    value = value.rstrip(".,;:!?")
    for opening, closing in (("(", ")"), ("[", "]")):
        while value.endswith(closing) and value.count(closing) > value.count(opening):
            value = value[:-1]
    return value.lower()


def quantity_prose(text):
    # In manuscript prose the TeX range 0.8--1.87 has two positive endpoints.
    # Keep explicit signs, including the negative end of a range such as -3---1.
    text = re.sub(r"(?<=\d)--(?=-?\d)", "–", text)
    return text.replace(r"\%", "%")


def inventory(text):
    citations = []
    for match in TEX_CITE.finditer(text):
        citations.extend(key.strip() for key in match.group(1).split(",") if key.strip())
    citations.extend(match.group(1).rstrip(".:,;") for match in PANDOC_CITE.finditer(text))
    # Mask identifiers before extracting quantities: DOI digits are not measurements.
    quantity_text = DOI.sub(" ", quantity_prose(text))
    quantity_text = TEX_CITE.sub(" ", quantity_text)
    quantity_text = PANDOC_CITE.sub(" ", quantity_text)
    measurements = list(MEASUREMENT.finditer(quantity_text))
    unit_tokens = Counter(re.sub(r"\s+", " ", m.group(2)) for m in measurements)
    unit_tokens.update(re.sub(r"\s+", " ", m.group(1)) for m in UNIT_LABEL.finditer(quantity_text))
    result = {
        "citation_keys": Counter(citations),
        "dois": Counter(clean_doi(m.group()) for m in DOI.finditer(text)),
        "numbers": Counter(m.group() for m in NUMBER.finditer(quantity_text)),
        "unit_tokens": unit_tokens,
        "measurements": Counter(m.group(1) + " " + re.sub(r"\s+", " ", m.group(2)) for m in measurements),
        "formulas": Counter(re.sub(r"\s+", " ", m.group()).strip() for m in MATH.finditer(text)),
    }
    for key, pattern in SEMANTIC.items():
        result["semantic_" + key] = Counter(m.group().lower() for m in pattern.finditer(text))
    return result


def location(text, match):
    start = text.rfind("\n", 0, match.start()) + 1
    end = text.find("\n", match.end())
    if end == -1:
        end = len(text)
    return {
        "line": text.count("\n", 0, match.start()) + 1,
        "matched": match.group(),
        "excerpt": text[start:end][:240],
    }


def associations(text):
    """Pair local clause context with its quantities. Reordered clauses compare equal."""
    result = Counter()
    for clause in re.split(r"(?<=[.!?])\s+|[。！？；;]|\n\s*\n", text):
        clause = DOI.sub("", TEX_CITE.sub("", quantity_prose(clause)))
        values = tuple(m.group() for m in NUMBER.finditer(clause))
        if values:
            context = " ".join(NUMBER.sub("#", clause).split())
            result[(context, values)] += 1
    return result


def related(entry):
    if entry.suffix.lower() != ".tex":
        return {}
    import prose_lint
    errors = []
    files = {str(p.relative_to(entry.parent)): p
             for p, _, _, _ in prose_lint.sources(entry, errors) if p != entry}
    if errors:
        raise ValueError("Unresolved manuscript inputs: " + " / ".join(errors))
    return files


def check(candidate, original=None):
    report = check_file(candidate, original)
    if original:
        paths = related(Path(candidate).expanduser().resolve())
        earlier = related(Path(original).expanduser().resolve())
        if paths or earlier:
            report["includes"] = sorted(paths)
        for name in sorted(paths.keys() | earlier.keys()):
            if name not in earlier or name not in paths:
                report["signals"].append(dict(code="changed_include", file=name,
                    message="Included source added" if name in paths else "Included source removed"))
                continue
            child = check_file(paths[name], earlier[name])
            if child["candidate"]["sha256"] != child["original"]["sha256"]:
                report["signals"].extend(dict(s, file=name) for s in child["signals"])
        if report["signals"]:
            report["status"] = "review_signals"
    return report


def check_file(candidate, original=None):
    path, text, digest = read_text(candidate)
    current = inventory(text)
    signals = []
    for match in PLACEHOLDER.finditer(text):
        signals.append({"code": "placeholder", "message": "Possible unfinished content; resolve or retain deliberately.", **location(text, match)})
    for match in STRONG_CLAIM.finditer(text):
        signals.append({"code": "strong_claim", "message": "Review whether evidence warrants this wording; the phrase may be legitimate.", **location(text, match)})
    previous = None
    if original is not None:
        original_path, original_text, original_digest = read_text(original)
        previous = {"path": str(original_path), "sha256": original_digest}
        original_inventory = inventory(original_text)
        if current["numbers"] == original_inventory["numbers"] and current["numbers"]:
            before, after = associations(original_text), associations(text)
            if before != after:
                def examples(diff):
                    return [dict(context=key[:200], values=values[:20])
                            for key, values in list(diff)[:5]]
                signals.append(dict(code="changed_quantity_context",
                    message="Same numbers, changed clauses or order. Check which result belongs to which method.",
                    before=examples(before-after), after=examples(after-before)))
        for category in current:
            removed = original_inventory[category] - current[category]
            added = current[category] - original_inventory[category]
            if removed or added:
                signals.append({
                    "code": "changed_" + category,
                    "message": "Token multiset changed. Check the original and revised claims in context; this may be intentional.",
                    "removed": dict(sorted(removed.items())),
                    "added": dict(sorted(added.items())),
                })
    return {
        "tool": "academic-writer/manuscript-check",
        "status": "review_signals" if signals else "no_signals",
        "candidate": {"path": str(path), "sha256": digest},
        "original": previous,
        "signals": signals,
        "inventory": {key: dict(sorted(value.items())) for key, value in current.items()},
        "limits": LIMITS,
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("text", help="Candidate UTF-8 .md, .txt, or .tex file (never modified)")
    parser.add_argument("--compare", metavar="ORIGINAL", help="Compare quantities and protected tokens, including literal TeX inputs")
    parser.add_argument("--json", action="store_true", help="Emit a machine-readable report")
    args = parser.parse_args(argv)
    try:
        report = check(args.text, args.compare)
    except (OSError, ValueError) as exc:
        if args.json:
            print(json.dumps({"status": "input_error", "error": str(exc)}, ensure_ascii=False))
        else:
            print("Input error: " + str(exc), file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print("Review signals: " + str(len(report["signals"])))
        for item in report["signals"]:
            where = " (line " + str(item["line"]) + ")" if "line" in item else ""
            print("- " + item["code"] + where + ": " + item["message"])
            if "excerpt" in item:
                print("  " + item["excerpt"])
            if "removed" in item:
                print("  removed: " + json.dumps(item["removed"], ensure_ascii=False))
                print("  added:   " + json.dumps(item["added"], ensure_ascii=False))
        print("\nLimits:")
        for limit in LIMITS:
            print("- " + limit)
    return 1 if report["signals"] else 0


if __name__ == "__main__":
    sys.exit(main())
