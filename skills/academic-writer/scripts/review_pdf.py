"""Build the clean and commented manuscripts locally, only for inspected TeX sources."""
from collections import defaultdict
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

from author_calls import load, save
from word_review import BLUE, marker, preamble


def compile_tex(source, entry, work, log, engine, locate=None):
    work.mkdir()
    # Keep auxiliary files and package side effects out of both source trees.
    shutil.copytree(source, work, dirs_exist_ok=True)
    if locate:
        path = work/entry
        raw = path.read_bytes()
        normal = preamble(locate).encode()
        if raw.count(normal) != 1:
            raise ValueError("Marked source differs from the revision record")
        path.write_bytes(raw.replace(normal,preamble(locate,locator=True).encode()))
    option = {"pdflatex":"-pdf","xelatex":"-xelatex","lualatex":"-lualatex"}[engine]
    cmd = ["latexmk","-norc",option,f"-{engine}={engine} -no-shell-escape %O %S",
           "-outdir=build","-interaction=nonstopmode","-halt-on-error",entry]
    with log.open("w") as stream:
        result = subprocess.run(cmd, cwd=work, stdout=stream, stderr=subprocess.STDOUT,
                                env=dict(os.environ,openin_any="p",openout_any="p"),timeout=240)
    pdf = work/"build"/Path(entry).with_suffix(".pdf")
    if result.returncode or not pdf.is_file():
        raise ValueError("TeX compilation failed. Inspect "+str(log))
    return pdf


def normalized_color(value):
    # PyMuPDF versions may truncate rather than round components.
    return tuple((((value >> shift)&255)+1)//8 for shift in (16,8,0))


def spans(page):
    for block in page.get_text("dict", flags=0)["blocks"]:
        for line in block.get("lines",[]):
            for span in line["spans"]:
                if span["text"].strip():
                    yield span


def glyphs(page):
    for block in page.get_text("rawdict",flags=0)["blocks"]:
        for line in block.get("lines",[]):
            for span in line["spans"]:
                for c in span["chars"]:
                    if not c["c"].isspace():
                        yield c["c"], tuple(round(v,1) for v in c["origin"]), span["color"]


def annotate(clean, blue, locator, destination, notes):
    import pymupdf as pdf
    codes = {normalized_color(marker(i)):row for i,row in enumerate(notes,1)}
    blue_color = normalized_color(int(BLUE,16))
    records = []
    with pdf.open(clean) as base, pdf.open(blue) as doc, pdf.open(locator) as locator_doc:
        if len(base)!=len(doc) or len(doc)!=len(locator_doc):
            raise ValueError("Page count changed. Inspect the two source editions")
        for index,page in enumerate(doc):
            probe = locator_doc[index]
            original = base[index]
            # Verify alignment before using any positions, even on pages containing floats.
            visible, markers, source = [list(glyphs(p)) for p in (page,probe,original)]
            if (page.rect!=probe.rect or len(visible)!=len(source) or len(markers)!=len(visible)
                    or any(v[:2]!=m[:2] or v[0]!=s[0] for v,m,s in zip(visible,markers,source))):
                raise ValueError(f"Text or locator mismatch on page {index+1}")
            # Compare individual glyphs as a span can split at line and font boundaries.
            for (_,_,color),(_,_,code),(_,_,prior) in zip(visible,markers,source):
                if normalized_color(color)==blue_color and prior!=color:
                    row = codes.get(normalized_color(code))
                    if not row or not row["blue"]:
                        raise ValueError(f"Missing rendered anchors for blue text on page {index+1}")
            grouped = defaultdict(list)
            snippets = defaultdict(list)
            blue_rects = [pdf.Rect(s["bbox"]) for s in spans(page)
                          if normalized_color(s["color"]) == blue_color]
            existing = {(s["color"],s["bbox"]) for s in spans(page)}
            for span in spans(probe):
                if (span["color"],span["bbox"]) in existing:
                    continue
                row = codes.get(normalized_color(span["color"]))
                if not row:
                    continue
                rect = pdf.Rect(span["bbox"])
                if rect.is_empty or rect.is_infinite:
                    raise ValueError("Unusable text position")
                center = (rect.tl+rect.br)/2
                if row["blue"] and not any(center in r for r in blue_rects):
                    raise ValueError("Locator outside its blue span: "+row["id"])
                grouped[row["id"]].append(rect)
                snippets[row["id"]].append(span["text"].strip())
            for row in notes:
                key = row["id"]
                if key not in grouped:
                    continue
                rects = grouped[key]
                # One native annotation per decision and page, with a quad for
                # every changed run. No page text or pictures are rasterized.
                annot = page.add_underline_annot(rects)
                annot.set_info(title="Academic Writer", subject=row["target"]+" · "+key,
                               content=row["reason"])
                annot.set_colors(stroke=(0,0.26,0.78))
                annot.set_opacity(0.24)
                annot.update()
                records.append(dict(id=key, page=index+1, target=row["target"],
                                    reason=row["reason"], runs=len(rects),
                                    excerpt=" ".join(snippets[key])[:96]))
        missing = {r["id"] for r in notes}-{r["id"] for r in records}
        if missing:
            raise ValueError("Missing rendered anchors for "+", ".join(sorted(missing)))
        doc.save(destination, garbage=3, deflate=True)
    with pdf.open(destination) as check:
        actual = [(page.number+1,a.info["subject"],a.info["content"],len(a.vertices)//4)
                  for page in check for a in page.annots()
                  if a.type[1]=="Underline" and a.info["title"]=="Academic Writer"]
        expected = [(r["page"],r["target"]+" · "+r["id"],r["reason"],r["runs"])
                    for r in records]
        if actual!=expected:
            raise ValueError("PDF annotations failed round-trip verification")
    return records


def build(directory, clean_only=False, entry=None, engine="pdflatex"):
    folder = Path(directory).resolve()
    meta = {} if clean_only else load(folder/"review.json")
    entry = entry or meta.get("entry") or "main.tex"
    if not re.fullmatch(r"[\w.-]+\.tex",entry) or not (folder/"manuscript"/entry).is_file():
        raise ValueError("Specify a main TeX filename in the source root")
    if any((folder/f).exists() for f in ("clean.pdf","review.pdf","unannotated.pdf","annotations.json")):
        raise ValueError("Use a fresh output for an existing PDF edition")
    with tempfile.TemporaryDirectory(dir=folder) as tmp:
        tmp = Path(tmp)
        clean = compile_tex(folder/"manuscript",entry,tmp/"clean",folder/"clean.log",engine)
        clean.rename(folder/"clean.pdf")
        if not clean_only:
            notes = meta["notes"]
            blue = compile_tex(folder/"marked",entry,tmp/"blue",folder/"marked.log",engine)
            blue.rename(folder/"unannotated.pdf")
            missing = [r["target"] for r in notes if not r["reason"]]
            if missing:
                raise ValueError("Supply an editorial reason for "+", ".join(sorted(set(missing))))
            locator = compile_tex(folder/"marked",entry,tmp/"map",folder/"map.log",engine,notes)
            result = annotate(folder/"clean.pdf",folder/"unannotated.pdf",locator,tmp/"review.pdf",notes)
            save(folder/"annotations.json",result)
            (tmp/"review.pdf").rename(folder/"review.pdf")
            (folder/"unannotated.pdf").unlink()


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", help="Fresh directory with manuscript/, marked/ and review.json")
    parser.add_argument("--trusted-tex", action="store_true", required=True)
    parser.add_argument("--engine", choices=["pdflatex","xelatex","lualatex"], default="pdflatex")
    args = parser.parse_args()
    build(args.directory, engine=args.engine)
