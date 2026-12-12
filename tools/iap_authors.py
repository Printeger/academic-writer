"""Bind the IAP manuscript to the general abstract studio without using prior drafts."""
from pilot_calls import Pilot, Sessions, load
from write_abstracts import iap_brief
from author_trial import fixed
import abstract_writer
from author_practice import practice
import authorship as studio

ROUTES = {"open": studio.AUTHORS, "control": ("editor",)*3,
          "fixed": ("discoverer", "inventor_fixed", "storyteller_fixed")}


def materials(source, name):
    fixed_input = fixed(source)
    free = name == "open"
    return dict(audience=source["audience"], format=studio.FORMAT,
                question="Discover the strongest scientific question in this work. You may challenge its emphasis." if free else fixed_input["question"],
                author_facts=source["body"] if free else fixed_input["source"],
                claim_conditions={
                    "scope": "Distinguish simulation from recorded replay wherever relevant.",
                    "comparison": "Keep each comparison attached to its own experiment and reference group."},
                audit_only=source["body"])


def originals(run, name):
    data = materials(run.source, name)
    legacy = abstract_writer.compose(iap_brief(run.source)) if name == "control" else None
    return studio.drafts(run, data, name, ROUTES[name], legacy)


def assignment(run, name, data, texts):
    if name != "control":
        return studio.pick(run, data, name, texts)
    # Only for this frozen trial. Never replace a null decision in the skill.
    try:
        return studio.pick(run, data, name, texts)
    except studio.Declined as exc:
        path = run.root / "private" / "control-supplement.json"
        if not path.exists():
            raise
        supplement = load(path)
        if supplement["response"] != exc.fingerprint or not supplement["reason"].strip():
            raise ValueError("Unrelated or undocumented supplementary comparison") from exc
        lookup, _ = studio.blind(run, "control-chief", texts)
        print("CONTROL REJECTED. Supplement only:", supplement["id"], flush=True)
        return lookup[supplement["id"]], exc.decision


def main():
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root")
    parser.add_argument("stage", choices=["draft", "pick", "finish"])
    parser.add_argument("name", choices=ROUTES)
    parser.add_argument("--authorized", action="store_true")
    args = parser.parse_args()
    run = Sessions(args.root, authorized=args.authorized)
    run.source = Pilot(args.root).source
    name = args.name
    texts = originals(run, name)
    if args.stage != "draft":
        data = materials(run.source, name)
        if args.stage == "pick":
            studio.pick(run, data, name, texts)
        else:
            selected, decision = assignment(run, name, data, texts)
            studio.finish(run, data, name, texts[selected], ROUTES[name][int(selected)], decision,
                          practice(run, run.source))


if __name__ == "__main__":
    main()
