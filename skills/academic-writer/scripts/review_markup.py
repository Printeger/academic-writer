"""Render a review round on a copy of the supplied PDF. No external calls."""
import argparse
from collections import defaultdict
import json
from pathlib import Path
import re
import tempfile
import unicodedata

import pymupdf as pdf
from author_calls import load, save
from illustrate import checksum

KINDS = {"check":"核对", "change":"建议修改", "option":"可选优化", "keep":"建议保留"}


def fold(text):
    value = unicodedata.normalize("NFKC", text).casefold()
    return "".join(c for c in value if not c.isspace() and c != "\xad")


def index_page(page):
    chars, points = [], []
    for block in page.get_text("rawdict", flags=0)["blocks"]:
        for line in block.get("lines", []):
            pieces = [c for s in line["spans"] for c in s["chars"]]
            for c in pieces:
                for part in fold(c["c"]):
                    chars.append(part)
                    points.append((id(line),c["bbox"]))
    return "".join(chars),points


def locate(page, index, sel):
    if "box" in sel:
        x,y,u,v = sel["box"]
        if not (0 <= x < u <= 1000 and 0 <= y < v <= 1000):
            raise ValueError("invalid region")
        w,h = page.rect.width/1000,page.rect.height/1000
        return [pdf.Rect(x*w,y*h,u*w,v*h)*page.derotation_matrix]
    text,points = index
    needle = fold(sel["quote"])
    if not needle:
        raise ValueError("empty quote")
    offsets = [m.start() for m in re.finditer("(?="+re.escape(needle)+")",text)]
    if not offsets:
        raise ValueError("quote not found")
    if len(offsets)>1 and "occurrence" not in sel:
        raise ValueError("ambiguous quote")
    n = sel.get("occurrence",1)
    if type(n) is not int or not 1<=n<=len(offsets):
        raise ValueError("invalid occurrence")
    start = offsets[n-1]
    lines = {}
    for line,bbox in points[start:start+len(needle)]:
        lines.setdefault(line,pdf.Rect(bbox)).include_rect(bbox)
    return list(lines.values())


def select(doc, record, corrections):
    if set(corrections)-{r["id"] for r in record["comments"]}:
        raise ValueError("Unknown review ID in location corrections")
    pages, items, pending = {}, [], []
    reviewers = {r["job"]:r for r in record["reviews"]}
    used = set()
    for note in record["comments"]:
        key = note["id"]
        if key in used:
            raise ValueError("Duplicate review ID")
        used.add(key)
        reviewer = reviewers[note["job"]]
        selectors = corrections.get(key,[note])
        if not isinstance(selectors,list) or not selectors:
            raise ValueError("Supply a nonempty list of anchors for "+key)
        for sel in selectors:
            i = sel["page"]
            row = dict(id=key,page=i,role=reviewer["role"],name=reviewer["name"],
                       color=reviewer["color"],quote=sel.get("quote",""),
                       title=note["title"],kind=note["kind"],why=note["why"],suggest=note["suggest"])
            if type(i) is not int or i not in reviewer["pages"] or not 1<=i<=len(doc):
                raise ValueError("Outside reviewed pages for "+key)
            page = doc[i-1]
            if i not in pages:
                pages[i] = index_page(page)
            try:
                rects = locate(page,pages[i],sel)
                if any(r.is_empty or r.is_infinite or not r.intersects(page.rect*page.derotation_matrix)
                       for r in rects):
                    raise ValueError("invalid page coordinates")
                items.append(dict(row,region="box" in sel,rects=[list(r) for r in rects]))
            except ValueError as exc:
                pending.append(dict(row,error=str(exc)))
    return sorted(items,key=lambda a:(a["page"],a["rects"][0][1],a["id"])),pending


def annotate(doc, items):
    previous = defaultdict(list)
    for item in items:
        i = item["page"]
        page = doc[i-1]
        rects = [pdf.Rect(r) for r in item["rects"]]
        color = tuple(x/255 for x in bytes.fromhex(item["color"]))
        if item["region"]:
            a = page.add_rect_annot(rects[0])
            a.set_border(width=1.5)
            a.set_opacity(.95)
        elif any((r & s).get_area() > .35*min(r.get_area(),s.get_area())
                 for r in rects for s in previous[i]):
            a = page.add_underline_annot(rects)
        else:
            a = page.add_highlight_annot(rects)
            a.set_opacity(.38)
        if not item["region"]:
            previous[i].extend(rects)
        subject = " · ".join((item["id"],KINDS[item["kind"]],item["title"]))
        content = item["why"]+"\n\n"+item["suggest"]
        a.set_info(title=item["name"]+" · "+item["role"],subject=subject,content=content)
        a.set_colors(stroke=color)
        a.update()
        item.update(xref=a.xref,annotation=a.type[1])
        item["display"] = [list(r*page.rotation_matrix) for r in rects]


def verify(source, output, items):
    with pdf.open(source) as original, pdf.open(output) as doc:
        if len(original)!=len(doc):
            raise ValueError("Page count changed")
        for p,q in zip(original,doc):
            if p.rect!=q.rect or fold(p.get_text())!=fold(q.get_text()):
                raise ValueError("Unexpected change on page "+str(q.number+1))
            for old in p.annots():
                other = q.load_annot(old.xref)
                if other.type!=old.type or other.info!=old.info:
                    raise ValueError("Changed pre-existing comment")
        for row in items:
            p = doc[row["page"]-1]
            a = p.load_annot(row["xref"])
            color = bytes(round(c*255) for c in a.colors["stroke"]).hex().upper()
            if (color!=row["color"] or a.info["title"]!=row["name"]+" · "+row["role"]
                    or a.info["subject"]!=" · ".join((row["id"],KINDS[row["kind"]],row["title"]))
                    or a.info["content"]!=row["why"]+"\n\n"+row["suggest"]
                    or a.type[1]!=row["annotation"]):
                raise ValueError("Native annotation changed: "+row["id"])
            anchors = [a.rect] if row["region"] else [
                pdf.Quad(a.vertices[j:j+4]).rect for j in range(0,len(a.vertices),4)]
            if len(anchors)!=len(row["rects"]) or not all(
                    r.intersects(pdf.Rect(s)) for r,s in zip(anchors,row["rects"])):
                raise ValueError("Misplaced annotation: "+row["id"])


def publish(source, record, dest, corrections=None):
    if checksum(source)!=record["source"]:
        raise ValueError("Source PDF changed")
    if dest.exists():
        raise ValueError("Use a fresh output directory")
    dest.parent.mkdir(exist_ok=True,parents=True)
    with tempfile.TemporaryDirectory(dir=dest.parent) as name:
        work = Path(name)
        with pdf.open(source) as doc:
            items,pending = select(doc,record,corrections or {})
            annotate(doc,items)
            doc.save(work/"review.pdf",deflate=True)
        verify(source,work/"review.pdf",items)
        save(work/"locations.json",dict(source=record["source"],placed=items,pending=pending))
        from review_reader import render
        render(source,record,items,pending,work/"review.html")
        work.rename(dest)
    return len(items), len(pending)


if __name__=="__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("pdf",type=Path)
    p.add_argument("round",type=Path)
    p.add_argument("output",type=Path)
    p.add_argument("--anchors",type=Path)
    a = p.parse_args()
    placed,pending = publish(a.pdf,load(a.round),a.output,load(a.anchors) if a.anchors else None)
    print(json.dumps(dict(placed=placed,pending=pending)))
    if pending:
        raise SystemExit("Unplaced comments in locations.json. Correct anchors in a fresh output.")
