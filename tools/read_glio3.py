"""Optional paired developer observation after GLIO3 edits have been frozen."""
import argparse
from pathlib import Path
from pilot_calls import Sessions, encode, load, save
from authorship import blind, parallel, unpack


def read(root, edition, authorized):
    targets = load(root/"run/edition.json")["targets"]
    revised = load(edition/"changes.json")["revised"]
    keys = ["abstract", "opening", "architecture", "regimes"]
    run = Sessions(root/"read", authorized=authorized)
    if authorized:
        run.root.mkdir(mode=0o700,exist_ok=True)
    lookup, items = blind(run, "order", dict(
        original={k:targets[k]["original"] for k in keys},
        delivered={k:revised[k] for k in keys}))

    def reader(role):
        order = items if role=="field_reader" else list(reversed(items))
        entries = [dict(id=f"T{n}", excerpts=row["text"]) for n,row in enumerate(order,1)]
        choices = {entry["id"]:lookup[row["id"]] for entry,row in zip(entries,order)}
        task = ("Two anonymous versions of the same passages. Which more clearly conveys "
                "the contribution and makes you want to read on? Focus on physical intuition, "
                "flow and specificity. Allow a tie or neither. In one sentence retell the insight, "
                "then state a concrete reason and one possible misunderstanding, if any. "
                "Respond in JSON with string keys pick (T1, T2, tie, neither), insight, reason, ambiguity.")
        answer = unpack(run.call(role,role,encode(dict(task=task,entries=entries))))
        pick = answer["pick"]
        if pick not in (*choices,"tie","neither"):
            raise ValueError("Unknown preference")
        return dict(answer=answer, mapping=choices, choice=choices.get(pick,pick))
    result = parallel(["field_reader","general_reader"], reader)
    path = run.root/"preferences.json"
    if authorized and not path.exists():
        save(path,result)
    if load(path)!=result:
        raise ValueError("Mismatched pair")
    print(encode(result))


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trial",type=Path)
    parser.add_argument("edition",type=Path)
    parser.add_argument("--authorized",action="store_true")
    args = parser.parse_args()
    read(args.trial,args.edition,args.authorized)
