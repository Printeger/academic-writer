"""Independent GLIO3 v0.7.4 check of the released sources and both rendered PDFs."""
from collections import Counter
import json
from pathlib import Path
import re
import subprocess
import sys
from zipfile import ZipFile

import pymupdf as pdf


def verify(previous, current):
    out = current/"edition"
    with ZipFile(previous/"GLIO3-v0.7.3-LaTeX.zip") as archive:
        names = archive.namelist()
        assert len(names) == 44
        for name in names:
            clean = (out/"manuscript"/name).read_bytes()
            marked = (out/"marked"/name).read_bytes()
            assert clean == archive.read(name), name
            if name.endswith(".tex"):
                marked = re.sub(rb"\\textcolor\{AWedit\d+\}\{([^{}]*)\}", rb"\1", marked)
                if name == "main.tex":
                    marked = re.sub(rb"\\usepackage\{xcolor\}\n\\definecolor\{AWrevision\}[^\n]+\n"
                                    rb"(?:\\colorlet\{AWedit\d+\}[^\n]+\n)+", b"", marked)
            assert marked == clean, name
    expected = json.loads((current/"reasons.json").read_text())
    reasons = Counter(r["why"] for rs in expected.values() for r in rs)
    assert len(expected)==10 and len(reasons)==21
    for name in ("clean.pdf", "review.pdf"):
        text = subprocess.check_output(["pdftotext", "-layout", out/name, "-"])
        assert text == (previous/"final/pages.txt").read_bytes(), name
    with pdf.open(out/"clean.pdf") as clean, pdf.open(out/"review.pdf") as review:
        assert len(clean)==len(review)==20
        assert not any(list(p.annots()) for p in clean)
        seen = Counter()
        pages = Counter()
        total = 0
        for page in review:
            rects = []
            for note in page.annots():
                assert note.type[1]=="Underline"
                seen[note.info["content"]] += 1
                pages[page.number+1] += 1
                points = note.vertices
                rects += [pdf.Quad(points[i:i+4]).rect for i in range(0,len(points),4)]
            for block in page.get_text("dict",flags=0)["blocks"]:
                for line in block.get("lines",[]):
                    for span in line["spans"]:
                        if span["color"] != 0x0041c8 or not span["text"].strip():
                            continue
                        r = pdf.Rect(span["bbox"])
                        assert any((r.tl+r.br)/2 in quad for quad in rects), span["text"]
                        total += 1
        assert seen==reasons and total>0
        page = review[0]
        first = page.first_annot
        first.set_info(content="测试回复")
        first.update()
        with pdf.open(stream=review.tobytes(),filetype="pdf") as copy:
            page = copy[0]
            assert page.first_annot.info["content"]=="测试回复"
        print("Files",len(names),"Pages",len(review),"Blue runs covered",total,
              "Notes by page",dict(pages),"Reasons",len(seen))


if __name__ == "__main__":
    verify(Path(sys.argv[1]),Path(sys.argv[2]))
