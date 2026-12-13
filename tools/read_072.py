"""Development-only text preference test. Never used as a writing gate."""
import argparse
from pathlib import Path
from author_compare import reader_page, human
from author_trial import record
from pilot_calls import Sessions, load, encode
from authorship import blind, READERS, parallel, unpack
from collaborate import strings, complete
from iap_072 import inputs


def compare(previous, root, authorized=False, response=None):
    material = inputs(previous)["iap"]
    old = load(previous/"private/open-result.json")
    old_call = load(previous/"calls/open-revision.json")
    if (old_call["output"].strip() != old["abstract"] or
            unpack(old_call["request"]["brief"])["material"] !=
            {k:v for k,v in material.items() if k != "audit_only"}):
        raise ValueError("Mismatched comparison")
    Sessions(previous).call("open-revision",old_call["request"]["role"],old_call["request"]["brief"])
    current = complete(Sessions(root/"iap"),material)
    texts = dict(previous=old["abstract"],current=current["abstract"])
    run = Sessions(root/"read",authorized=authorized)
    lookup,edition = reader_page(run,texts,material["audit_only"])
    if response:
        print(human(load(response),lookup,edition))

    def read(role):
        lookup,entries = blind(run,role,texts)
        impressions = {}
        for row in entries:
            task = ("Read this one anonymous abstract. What main finding would you retell in "
                    "one sentence? What single comparison or figure would you look for? "
                    "JSON only, two string fields idea and expected.")
            raw = run.call(role+"-"+row["id"],role,encode(dict(task=task,abstract=row["text"])))
            impressions[lookup[row["id"]]] = strings(unpack(raw),("idea","expected"))
        task = ("Which anonymous paper would you open first? Allow ties and neither. "
                "Only judging interest and clarity as a reader. JSON only, string fields "
                "pick (P1, P2, tie or neither) and reason (brief).")
        raw = run.call(role+"-preference",role,encode(dict(task=task,entries=entries)))
        vote = strings(unpack(raw),("pick","reason"))
        if vote["pick"] not in (*lookup,"tie","neither"):
            raise ValueError("Unknown preference")
        return dict(preference=lookup.get(vote["pick"],vote["pick"]),
                    reason=vote["reason"],impressions=impressions)
    votes = parallel(READERS, read)
    record(run,"comparison",votes)
    return votes


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("previous",type=Path)
    parser.add_argument("root",type=Path)
    parser.add_argument("--authorized",action="store_true")
    parser.add_argument("--response",type=Path)
    args = parser.parse_args()
    votes = compare(args.previous,args.root,args.authorized,args.response)
    print({k:v["preference"] for k,v in votes.items()})
