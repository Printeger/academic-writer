"""Bind the IAP manuscript to the general abstract studio without using prior drafts."""
from pilot_calls import Pilot, Sessions, encode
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
        selected, decision = studio.pick(run, data, name, texts)
        if args.stage == "finish":
            studio.finish(run, data, name, texts[selected], ROUTES[name][int(selected)], decision,
                          practice(run, run.source))


if __name__ == "__main__":
    main()
