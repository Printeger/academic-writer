"""Create the declared scope from the original GLIO3 reconstruction."""
import json
from pathlib import Path
import sys

root = Path(sys.argv[1])
read = {"main.tex": [30,54]}
for group in ("sections","floats","tables"):
    for path in sorted((root/group).glob("*.tex")):
        if path.stem != "biographies":
            read[path.relative_to(root).as_posix()] = []
n, i, d = "narrative_author", "invention_author", "discovery_author"
targets = {
    "abstract":["main.tex",31,53,d,"REWRITE"],
    "opening":["sections/introduction.tex",3,13,n,"REWRITE"],
    "history":["sections/introduction.tex",15,29,n,"REFINE"],
    "puzzle":["sections/introduction.tex",31,46,n,"REWRITE"],
    "approach":["sections/introduction.tex",48,64,n,"REFINE"],
    "notation":["sections/method.tex",3,8,i,"KEEP"],
    "architecture":["sections/method.tex",29,31,i,"REWRITE"],
    "projection":["sections/method.tex",76,82,i,"REFINE"],
    "regimes":["sections/adaptation.tex",3,11,i,"REWRITE"],
    "figure":["floats/fig1.tex",4,14,i,"REFINE"],
    "protocol":["sections/evaluation.tex",5,6,d,"REFINE"],
    "closing":["sections/conclusion.tex",3,19,d,"REWRITE"]
}
print(json.dumps(dict(goal="Revise the existing English GLIO3 paper for robotics peers. Give the introduction and methods a clear physical argument and align the abstract, figure 1 caption, evaluation opening and conclusion. Keep the contribution list and all experimental records.",
    decisions=["Preserve mathematical notation, named methods, experimental conditions and attribution. Keep the original title and all citations.",
               "Prioritize insight over exhaustive metrics in the abstract and conclusion. Keep batch and online results distinct. Preserve future work."],
    read=read,targets=targets),indent=2))
