"""Verify the local 0.7.3 trial independently of the paragraph assembly code."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tempfile
from zipfile import ZipFile

import pymupdf as pdf

ORIGINAL = "8297505a5a212cea34613e3328cd2577d149d9870dd0f4ff719b2d1795632fb9"
SOURCE = "68ef6f6e30842852b216572a767df584e7424d7bc53dfeb953e06f2c86f280a3"


def require(value, message):
    if not value:
        raise ValueError(message)


def load(path):
    return json.loads(path.read_bytes())


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def tables(doc):
    result = {}
    for page in doc:
        for key, body in re.findall(r"TABLE ([IVX]+)\n(.*?)Note:", page.get_text(), re.S):
            require(key not in result, "Table duplicated")
            result[key] = re.findall(r"\d+(?:\.\d+)?", body)
    return result


def verify(g, trial, edition):
    original = g/"Paper2_TRO_GLIO3_LaTeX.pdf"
    archive = g/"GLIO3_LaTeX.zip"
    require(sha(original) == ORIGINAL and sha(archive) == SOURCE, "Wrong original")
    manuscript = edition/"manuscript"
    record = load(edition/"changes.json")
    targets = load(trial/"scope.json")["targets"]
    require(set(record["revised"]) == {k for k,v in targets.items() if v[-1]!="KEEP"},
            "Missing targets or protected passage edited")
    source = trial/"original"
    with ZipFile(archive) as z, tempfile.TemporaryDirectory() as directory:
        for item in z.infolist():
            if item.is_dir():
                continue
            name = item.filename
            before = z.read(name)
            require(before == (source/name).read_bytes(), "Original changed: "+name)
            if name in record["files"]:
                p = Path(directory)/name
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_bytes(before)
            else:
                require(before == (manuscript/name).read_bytes(), "Unlisted edit: "+name)
        subprocess.run(["git","apply","--whitespace=nowarn",str((edition/"changes.patch").resolve())],
                       cwd=directory,check=True)
        for name, row in record["files"].items():
            raw = (source/name).read_text().splitlines(keepends=True)
            require(sha(Path(directory)/name) == row["after"] == sha(manuscript/name)
                    and sha(source/name)==row["before"], "Patch mismatch: "+name)
            changes = [(v[1],v[2],record["revised"][k]) for k,v in targets.items()
                       if v[0]==name and k in record["revised"]]
            for start,end,text in sorted(changes,reverse=True):
                raw[start-1:end] = [text+"\n"]
            require("".join(raw)==(manuscript/name).read_text(),"Unapproved region changed: "+name)
    aux = (manuscript/"build/main.aux").read_text()
    log = (manuscript/"build/main.log").read_text()
    require(not re.search(r"undefined|multiply defined|Overfull|Missing character|^!", log, re.M|re.I),
            "Inspect LaTeX diagnostics")
    for code, labels in [("eq",range(1,30)),("fig",range(1,11)),("alg",[1,2]),
                         ("tab","I II III IV V VI VII VIII IX X XI".split())]:
        pairs = re.findall(r"\\newlabel\{"+code+r":(\w+)\}\{\{(\w+)\}",aux)
        require(pairs == [(str(i),str(i)) for i in labels], "Broken numbering: "+code)
    require(re.findall(r"\\bibcite\{r(\d+)\}",aux)==list(map(str,range(1,43))), "Bibliography changed")
    def citations(root):
        return Counter(key for path in root.rglob("*.tex")
                       for row in re.findall(r"\\cite\{([^{}]+)\}",path.read_text())
                       for key in row.split(","))
    require(citations(source)==citations(manuscript), "Citation changes")
    with pdf.open(original) as old, pdf.open(manuscript/"build/main.pdf") as new:
        stored = tables(old)
        require(len(stored)==11 and stored==tables(new), "Check table measurements")
        for page in new:
            require(page.get_pixmap().width==612 and page.get_text().strip(), "Check page")
        print(len(new), "pages rendered,", sum(map(len,stored.values())), "table tokens matched")
    print("Patch verified, changed files",sorted(record["files"]))
    print("PDF",sha(manuscript/"build/main.pdf"))


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ("glio", "trial", "edition"):
        parser.add_argument(name,type=Path)
    args=parser.parse_args()
    verify(args.glio,args.trial,args.edition)
