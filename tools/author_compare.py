"""Blind reading of the IAP trial. Author/model IDs stay outside the reader page."""
import argparse
from pathlib import Path
from pilot_calls import Pilot, Sessions, digest, encode, load
from author_trial import record
from iap_authors import ROUTES, originals, materials, assignment
from author_practice import practice
from author_eval import evaluate
import authorship as studio


def reader_page(run, texts, body):
    lookup, entries = studio.blind(run, "human", texts)
    edition = digest(encode([entries, body]))
    packet = encode(dict(edition=edition, entries=entries, body=body)).replace("<", r"\u003c")
    template = Path(__file__).with_name("author_read.html").read_text()
    html = template.replace("__BUNDLE__", packet)
    file = run.root / "reader.html"
    if file.exists():
        if file.read_text() != html:
            raise ValueError("Reader page differs")
    elif run.authorized:
        with file.open("x", encoding="utf8") as stream:
            stream.write(html)
    else:
        raise ValueError("Missing reader page")
    return lookup, edition


def human(vote, lookup, edition):
    if (vote.get("edition") != edition or [a["id"] for a in vote["answers"]] != list(lookup)
            or not isinstance(vote.get("picks"), list)
            or len(set(vote["picks"])) != len(vote["picks"]) or not set(vote["picks"]) <= lookup.keys()
            or not all(isinstance(v, str) and v.strip() for v in [vote["support"], vote["reason"]] +
                       [a[k] for a in vote["answers"] for k in ("idea", "expect")])):
        raise ValueError("Incomplete or stale human response")
    return dict(vote, selected=[lookup[k] for k in vote["picks"]])


def compare(run, stage, response=None):
    texts = {}
    for name, roles in ROUTES.items():
        before = originals(run, name)
        if stage == "drafts":
            texts.update({name + "-" + k: text for k, text in before.items()})
            continue
        data = materials(run.source, name)
        selected, decision = assignment(run, name, data, before)
        result = studio.finish(run, data, name, before[selected], roles[int(selected)],
                               decision, practice(run, run.source))
        texts[name] = result["abstract"]
    if stage == "workflow":
        lookup, edition = reader_page(run, texts, run.source["body"])
        if response:
            print(encode(human(load(response), lookup, edition)))
    evaluation = evaluate(run, stage, texts, run.source["body"])
    record(run, stage, evaluation)
    print(evaluation["results"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root")
    parser.add_argument("stage", choices=["drafts", "workflow"])
    parser.add_argument("--response", type=Path)
    parser.add_argument("--authorized", action="store_true")
    args = parser.parse_args()
    run = Sessions(args.root, authorized=args.authorized)
    run.source = Pilot(args.root).source
    compare(run, args.stage, args.response)
