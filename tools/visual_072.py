"""Assemble the tested visual edition using only local, versioned IAP inputs."""
import argparse
import csv
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from pilot_calls import load, save
from illustrate import checksum, artifacts

PAPER = Path("docs/PAPER/nc_manuscript_v1")
DATA = Path("docs/EXPERIMENTS/iap_nc_v2_isotrace/source_data_isovar_v1/stage2a_truth_pairs.csv")


def verify_csv(repo, work):
    def records(path):
        with path.open(newline="") as stream:
            return list(csv.DictReader(stream))
    source = records(repo/DATA)
    plotted = records(work/"plotted.csv")
    if len(source) != 6 or len(plotted) != 6 or records(work/"pairs.csv") != source:
        raise ValueError("Expected six source pairs")
    for row,output in zip(source,plotted):
        for field in row:
            if field.endswith("_m"):
                if float(row[field]) != float(output[field]):
                    raise ValueError("Changed measurement")
            elif row[field]!=output[field]:
                raise ValueError("Changed source identity")
        left,right = (float(row[k+"_north_rmse_m"]) for k in ("left","right"))
        if (left<right) != (row["predicted_lower_side"]=="left"):
            raise ValueError("Lower side mismatch")
    return len(source)


def redraw(work):
    env=dict(os.environ,SOURCE_DATE_EPOCH="0",PYTHONHASHSEED="0",MPLBACKEND="Agg")
    with tempfile.TemporaryDirectory() as folder:
        fresh=Path(folder)
        shutil.copyfile(work/"render.py",fresh/"render.py")
        subprocess.run([sys.executable,"-I","-c",
                        "import runpy; runpy.run_path('render.py')['render_concept']()"],
                       cwd=fresh,check=True,env=env)
        if (checksum(fresh/"concept.png")!=checksum(work/"concept.png")
                or any(fresh.glob("evidence.*")) or (fresh/"plotted.csv").exists()):
            raise ValueError("Unexpected output without measurements")
        print("Reproduced concept alone without data")
    with tempfile.TemporaryDirectory() as folder:
        fresh=Path(folder)
        for file in ("render.py","pairs.csv"):
            shutil.copyfile(work/file,fresh/file)
        subprocess.run([sys.executable,"-I","render.py"],cwd=fresh,check=True,
                       env=env)
        artifacts(fresh,True)
        for f in ("concept.png","evidence.png","plotted.csv"):
            if checksum(work/f)!=checksum(fresh/f):
                raise ValueError("Redraw changed "+f)


def escape(text):
    table = {"%":r"\%", "&":r"\&", "#":r"\#", "_":r"\_", "$":r"\$", "{":r"\{",
             "}":r"\}", "\\":r"\textbackslash{}", "–":"--", "—":"---", "’":"'",
             "−":"-", "≥":r"$\geq$", "≤":r"$\leq$", "°":r"$^\circ$",
             "^":r"\textasciicircum{}", "~":r"\textasciitilde{}"}
    return "".join(table.get(ch,ch) for ch in text)


def integrate(repo, root, work, destination):
    source=repo/PAPER
    destination.mkdir(parents=True)
    for name in ("sections","figures"):
        shutil.copytree(source/name,destination/name)
    for name in ("references.bib","main.tex"):
        shutil.copy2(source/name,destination/name)
    for name in ("concept.pdf","evidence.pdf"):
        shutil.copyfile(work/name,destination/"figures"/("aw-"+name))
    version=load(root/"iap/writing.json")
    main=destination/"main.tex"
    start,rest=main.read_text().split(r"\begin{abstract}")
    _,end=rest.split(r"\end{abstract}")
    main.write_text(start+r"\begin{abstract}"+"\n"+escape(version["abstract"])+"\n"+r"\end{abstract}"+end)
    section=destination/"sections/02_results.tex"
    anchor=r"\subsection*{Bias-cone symmetry breaking at matched directional variance}"
    text=section.read_text()
    if text.count(anchor)!=1:
        raise ValueError("Unexpected manuscript edition")
    insert=(Path(__file__).with_name("iap_visual_page.tex")).read_text()
    section.write_text(text.replace(anchor,insert+"\n"+anchor))
    run=["pdflatex","-no-shell-escape","-interaction=nonstopmode","-halt-on-error","main.tex"]
    with (destination/"build.log").open("w") as stream:
        for command in (run,["bibtex","main"],run,run):
            subprocess.run(command,cwd=destination,check=True,stdout=stream,stderr=subprocess.STDOUT)
    log=(destination/"main.log").read_text(errors="replace")
    if "There were undefined references" in log:
        raise ValueError("Unresolved references")
    pages=subprocess.check_output(["pdftotext","-layout","main.pdf","-"],cwd=destination,text=True).split("\f")
    page=next(i for i,p in enumerate(pages,1) if "A mirrored fork" in p)
    if "Six fixed-route pairs" not in pages[page-1]:
        raise ValueError("Figures separated. Inspect compiled pages.")
    subprocess.run(["pdftoppm","-f",str(page),"-l",str(page),"-singlefile","-scale-to","1480",
                    "-png","main.pdf","page"],cwd=destination,check=True)
    save(destination/"edition.json",dict(page=page,output=checksum(destination/"main.pdf"),
                                          original=checksum(source/"main.tex")))
    print("compiled page", page)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo",type=Path)
    parser.add_argument("root",type=Path)
    parser.add_argument("--work",default="rendered")
    parser.add_argument("--build",type=Path)
    args=parser.parse_args()
    work=args.root/"art"/args.work
    print("Verified CSV rows",verify_csv(args.repo,work))
    redraw(work)
    if args.build:
        integrate(args.repo,args.root,work,args.build)
