"""Independent checks of the GLIO3 coauthor-reading trial. Run with both private results paths."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

import pymupdf as pdf


def read(path):
    return json.loads(path.read_text(encoding="utf8"))


def text(path):
    return subprocess.check_output(["pdftotext","-layout",path,"-"])


def verify(previous, current):
    source = previous/"edition/clean.pdf"
    notes = current/"review/review.pdf"
    revised = current/"revised"
    clean = revised/"clean.pdf"
    blue = revised/"review.pdf"
    record = read(current/"run/round.json")
    assert hashlib.sha256(source.read_bytes()).hexdigest()==record["source"]
    assert text(source)==text(notes)
    def render(path):
        return subprocess.check_output(["pdftoppm","-hide-annotations","-r","72",path])
    assert render(source)==render(notes)
    assert text(clean)==text(blue)
    comments = {r["id"]:r for r in record["comments"]}
    assert len(comments)==len(record["comments"])
    colors = {r["job"]:r["color"] for r in record["reviews"]}
    assert len(set(colors.values()))==7
    seen, types = set(), Counter()
    with pdf.open(source) as old, pdf.open(notes) as doc:
        assert len(old)==len(doc)==20
        for p,q in zip(old,doc):
            assert p.read_contents()==q.read_contents()
            for a in q.annots():
                key = a.info["subject"].split(" · ")[0]
                assert key not in seen
                seen.add(key)
                c = comments[key]
                assert c["page"]==p.number+1
                assert c["why"] in a.info["content"] and c["suggest"] in a.info["content"]
                assert bytes(round(v*255) for v in a.colors["stroke"]).hex().upper()==colors[c["job"]]
                assert a.rect.intersects(q.rect)
                types[a.type[1]]+=1
        assert seen==set(comments)
    # Remove annotations on two in-memory copies. The hide flag alone can still
    # select a transparency rendering path even when no markup is displayed.
    def stripped(path):
        with pdf.open(path) as doc:
            for i in range(len(doc)):
                doc.xref_set_key(doc.page_xref(i),"Annots","null")
            return pdf.open(stream=doc.tobytes(),filetype="pdf")
    with stripped(source) as a, stripped(notes) as b:
        assert all(p.get_pixmap().samples==q.get_pixmap().samples for p,q in zip(a,b))
    print("Review",len(seen),types)
    with pdf.open(clean) as base, pdf.open(blue) as marked:
        assert len(base)==len(marked)==20
        assert not any(list(p.annots()) for p in base)
        assert "0.99 to 3.78 m online and from 0.80 to 1.87 m in batch" in " ".join(base[0].get_text().split())
        edited = " ".join(" ".join(p.get_text().split()) for p in base)
        for phrase in ("300 s segment of the 2,311 s sequence","2D AND Z ERRORS ARE RMSE IN METERS",
                       "brief tunnel lock beneath an overpass","in both modes"):
            assert phrase in edited,phrase
        assert "521.6 to 16.7" not in edited
        runs = count = 0
        linked = set()
        for p in marked:
            boxes = []
            for a in p.annots():
                assert a.type[1]=="Underline" and a.info["title"]=="Academic Writer"
                linked.update(re.findall(r"\b[A-Z]\d*-\d{2,}\b",a.info["content"]))
                count+=1
                boxes.extend(pdf.Quad(a.vertices[j:j+4]).rect for j in range(0,len(a.vertices),4))
            for b in p.get_text("dict",flags=0)["blocks"]:
                for line in b.get("lines",[]):
                    for s in line["spans"]:
                        if s["color"]!=0x0041c8 or not s["text"].strip():
                            continue
                        r = pdf.Rect(s["bbox"])
                        assert any((r.tl+r.br)/2 in box for box in boxes)
                        runs+=1
        print("Revised",runs,"blue runs",count,"comments",len(linked),"IDs")
    changed = read(revised/"changes.json")
    for name,row in changed["files"].items():
        assert row["before"]==hashlib.sha256((previous/"edition/manuscript"/name).read_bytes()).hexdigest()
        assert row["after"]==hashlib.sha256((revised/"manuscript"/name).read_bytes()).hexdigest()
    decisions = read(current/"approved-check/resolution.json")
    assert {r["id"] for r in decisions}==set(comments)
    assert {r["id"] for r in decisions if r["targets"]}==linked
    print("Actions",Counter(r["decision"] for r in decisions))
    print("Recheck",Counter(r["verification"]["status"] for r in decisions))
    calls = set()
    for name in ("run","chair","writers","check","final-check","approved-check"):
        folder = current/name
        for f in (folder/"calls").glob("*.json"):
            row = read(f)
            assert row["receipt"]["reported_model"]==row["request"]["model"]
            calls.add(row["receipt"]["session_id"])
        for f in folder.glob("*V*.json"):
            row = read(f)
            calls.add(row["session"])
    print("Returned session IDs",len(calls))


if __name__=="__main__":
    verify(Path(sys.argv[1]),Path(sys.argv[2]))
