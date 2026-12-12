"""Exploratory only. Never pool this post-selection probe with the registered trial."""
import argparse
from pilot_calls import Sessions, Pilot
from author_trial import record
from author_eval import evaluate
from iap_authors import materials, originals, ROUTES
from author_practice import practice
import authorship as studio


def probe(run, stage):
    data = materials(run.source, "open")
    new = studio.retell(run, data, "probe")
    issues = studio.science(run, "probe-verify", "author_scientist", data, new)
    print("issues", issues)
    if stage == "compare":
        texts = originals(run, "open")
        selected, decision = studio.pick(run, data, "open", texts)
        chosen = studio.finish(run, data, "open", texts[selected], ROUTES["open"][int(selected)],
                               decision, practice(run, run.source))
        edition = dict(first=texts["2"], retold=new, revised=chosen["abstract"])
        evaluation = evaluate(run, "probe", edition, data["audit_only"])
        record(run, "probe", evaluation)
        print(evaluation["results"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root")
    parser.add_argument("stage", choices=["write", "compare"])
    parser.add_argument("--authorized", action="store_true")
    args = parser.parse_args()
    run = Sessions(args.root, authorized=args.authorized)
    run.source = Pilot(args.root).source
    probe(run, args.stage)
