"""Offline verification of both 0.7.2 manuscript examples and the IAP reading study."""
import argparse
from collections import Counter
from pathlib import Path
from pilot_calls import Sessions,load
from iap_072 import inputs
from read_072 import compare
from source_cases import check
from collaborate import AUTHORS,complete
from illustrate import inspect, source_only, checksum,artifacts
from visual_072 import verify_csv,DATA,PAPER


def audit(previous,root,repo,export=None):
    ids=set()
    costs=Counter()
    def unique(session):
        if not session or session in ids:
            raise ValueError("Missing or reused session")
        ids.add(session)
    papers=inputs(previous)
    output=["# IAP · 0.7.2","先完成匿名初读，再打开稿件记录。"]
    for name,material in papers.items():
        run=Sessions(root/name)
        if load(run.root/"material.json")!=material:
            raise ValueError("Material drift")
        row=complete(run,material,name=="planned")
        files=list((run.root/"calls").glob("*.json"))
        roles=Counter(load(file)["request"]["role"] for file in files)
        expected=Counter([*AUTHORS,row["author"],"corresponding_author","source_scholar"])
        if roles!=expected:
            raise ValueError("Unexpected writing roles")
        print(name,row["author"],len(row["abstract"].split()),"words",
              len(row["corrections"]),"corrections",len(row["notes"]),"unresolved",roles)
        output.extend(["## "+name,"### 修订稿",row["abstract"],"### 入选意图",row["intent"],
                       "### 通讯作者的选择",*list(row["decision"][k] for k in ("reason","strengthen","leave_out"))])
        for role in AUTHORS:
            from authorship import unpack
            draft=unpack(load(run.root/"calls"/("draft-"+role+".json"))["output"])
            output.extend(["### "+role,draft["intent"],draft["abstract"]])
        for item in row["notes"]+row["corrections"]:
            output.append(item["span"]+" — "+item["reason"])
    fixture=check(root/"check")
    if (len(fixture["corrections"])!=6 or fixture["notes"] or
            fixture["abstract"]!="Our method halved the median delay. The final median was 8 ms. We collected these timings in simulation. The warehouse study is planned. Reference [1] reported battery life."):
        raise ValueError("Copy check regression")
    votes=compare(previous,root)
    output.extend(["## 0.7.1",load(previous/"private/open-result.json")["abstract"],"## 匿名初读"])
    for k,v in votes.items():
        print(k,v["preference"])
        output.extend(["### "+k+" · "+v["preference"],v["reason"]])
        for name,read in v["impressions"].items():
            output.extend(["#### "+name,read["idea"],read["expected"]])
    for file in root.glob("*/calls/*.json"):
        row=load(file)
        unique(row["receipt"]["session_id"])
        costs[file.parents[1].name]+=round(row["seconds"],1)
    if len(ids)!=22:
        raise ValueError("Incomplete test")
    art=root/"art"
    folder=art/load(art/"design.json")["folder"]/"work"
    _,design=inspect(art,sorted(folder.glob("*.png")),(art/"brief.txt").read_text(),False)
    script=source_only(art,design+"\n"+(art/"directions.txt").read_text(),
                       art/load(art/"source.json")["folder"]/"work"/"pairs.csv",False)
    if checksum(script.parent/"pairs.csv")!=checksum(repo/DATA):
        raise ValueError("Unexpected data")
    work=art/"rendered"
    if artifacts(work,True)!=load(work/"manifest.json") or checksum(work/"render.py")!=checksum(script):
        raise ValueError("Check the generated edition")
    print("CSV",verify_csv(repo,work))
    inspect(art,[work/"concept.png",work/"evidence.png"],(art/"brief.txt").read_text(),False,True)
    for name in ("design","source","inspect"):
        record=load(art/(name+".json"))
        unique(record["session"])
        costs[name]=round(record["seconds"],1)
    proof=root/"proof"
    inspect(proof,[proof/"earlier/paper/page.png"],(art/"brief.txt").read_text(),False,True)
    feedback=load(proof/"inspect.json")
    unique(feedback["session"])
    costs["proof"]=round(feedback["seconds"],1)
    final=art/"final"
    if artifacts(final,True)!=load(final/"manifest.json") or verify_csv(repo,final)!=6:
        raise ValueError("Check the final artwork")
    for name in ("concept","evidence"):
        if checksum(final/(name+".pdf"))!=checksum(root/"paper/figures"/("aw-"+name+".pdf")):
            raise ValueError("Different artwork in the compiled manuscript")
    edition=load(root/"paper/edition.json")
    if (checksum(root/"paper/main.pdf")!=edition["output"] or
            checksum(repo/PAPER/"main.tex")!=edition["original"]):
        raise ValueError("Manuscript changed")
    print("Verified independent sessions",len(ids),"seconds by stage",costs)
    if export:
        with export.open("x") as stream:
            stream.write("\n\n".join(output)+"\n")


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("previous",type=Path)
    parser.add_argument("root",type=Path)
    parser.add_argument("repo",type=Path)
    parser.add_argument("--export",type=Path)
    args=parser.parse_args()
    audit(args.previous,args.root,args.repo,args.export)
