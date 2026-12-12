"""Freeze the audited NC revision, without the old abstract or user conversations."""
import argparse
import hashlib
import html
import json
import re
import subprocess
from pathlib import Path

REVISION = "fba010366ccfd9ffc56d50d10065830272cb897d"
SOURCES = ("2310.10943", "1804.04811")


def read_exemplar(folder, arxiv):
    page = (folder / (arxiv + ".html")).read_text()
    part = re.search(r'<blockquote class="abstract mathjax">(.*?)</blockquote>', page, re.S)
    if not part or arxiv not in page:
        raise ValueError("Missing arXiv abstract " + arxiv)
    text = html.unescape(re.sub("<[^>]+>", "", part[1])).strip().removeprefix("Abstract:")
    if len(text.split()) < 50:
        raise ValueError("Truncated exemplar")
    return {"source": "https://arxiv.org/abs/" + arxiv, "scope": "abstract", "text": text.strip()}


def freeze(repo, root):
    sections = {}
    for name in ("01_intro", "02_results", "03_discussion", "04_methods", "05_availability"):
        path = "docs/PAPER/nc_manuscript_v1/sections/" + name + ".tex"
        sections[name] = subprocess.check_output(
            ["git", "-C", repo, "show", REVISION + ":" + path]).decode()
    if any("begin{abstract}" in x for x in sections.values()):
        raise ValueError("Abstract leakage")
    exemplars = [read_exemplar(root / "sources", key) for key in SOURCES]
    base = {"revision": REVISION, "body": sections, "exemplars": exemplars,
            "position": "How do risk-aware route choice and rejection of faulty positioning measurements separately affect aerial navigation?",
            "audience": "Cross-disciplinary readers of Nature Communications",
            "venue": "NC manuscript. Trial budget only, one English paragraph, at most 200 whitespace-delimited words.",
            "voice": "Concrete scientific English for readers beyond navigation specialists."}
    raw = json.dumps(base, ensure_ascii=False, sort_keys=True).encode()
    with (root / "frozen.json").open("xb") as handle:
        handle.write(raw)
    print(hashlib.sha256(raw).hexdigest())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", type=Path)
    parser.add_argument("root", type=Path)
    args = parser.parse_args()
    freeze(args.repo, args.root)
