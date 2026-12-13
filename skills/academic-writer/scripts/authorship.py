"""Generate or resume independent abstract candidates and a blind editorial decision."""
import argparse
import json
import secrets
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from author_calls import Sessions, digest, encode, load, save

AUTHORS = ("discoverer", "inventor", "storyteller")
READERS = ("field_reader", "general_reader", "independent_reader")
FORMAT = ("One self-contained English research abstract, one paragraph, at most 200 "
          "whitespace-delimited words. No heading, notes, citations or markup. Finish when "
          "the reader understands the discovery. You need not spend the budget.")
ART = ("Think as the first author. Find a question a colleague might get wrong before "
       "seeing this evidence. Choose one pivotal comparison, not a catalogue. Discard "
       "unnecessary details, even costly work. A concrete condition can delimit an inference "
       "without an inventory of disclaimers. Keep contrary results that change its meaning. "
       "Open with a scientific tension, observation or idea of your choosing. Let the finding "
       "change something for the reader. Return only the abstract.")


def parallel(items, fn, workers=3):
    with ThreadPoolExecutor(max_workers=workers) as pool:
        return dict(zip(items, pool.map(fn, items)))


def check_material(data):
    if not isinstance(data, dict) or set(data) != {
            "audience", "format", "question", "author_facts", "claim_conditions", "audit_only"}:
        raise ValueError("Expected only the six scientific material fields")
    for k in ("audience", "format", "question"):
        if not isinstance(data[k], str) or not data[k].strip():
            raise ValueError("Missing " + k)
    for k in ("author_facts", "claim_conditions", "audit_only"):
        if not isinstance(data[k], dict) or not data[k] or not all(
                isinstance(v, str) and v.strip() for v in data[k].values()):
            raise ValueError("Expected nonempty named text passages in " + k)


def public(data):
    check_material(data)
    return {k: data[k] for k in ("audience", "format", "question", "author_facts", "claim_conditions")}


def drafts(run, data, name="paper", roles=AUTHORS, legacy=None):
    view = public(data)
    if legacy is None:
        prompt = encode(dict(task=ART, material=view))
    else:
        prompt = legacy
    jobs = {str(i): role for i, role in enumerate(roles)}
    return parallel(jobs, lambda i: run.call(name + "-draft-" + i, jobs[i], prompt))


def unpack(output):
    value = output.strip()
    fence = chr(96)*3
    if value.startswith(fence) and value.endswith(fence):
        value = value[3:-3].strip().removeprefix("json").strip()
    parsed = json.loads(value)
    if not isinstance(parsed, dict):
        raise ValueError("Expected a JSON object")
    return parsed


def blind(run, name, texts):
    """Only the private mapping knows writer identity. Bind the order to the edition."""
    path = run.root / "private" / (name + ".json")
    identity = digest(encode(texts))
    if not path.exists():
        if not run.authorized:
            raise ValueError("Missing assignment")
        keys = sorted(texts)
        secrets.SystemRandom().shuffle(keys)
        save(path, dict(edition=identity, order=keys))
    mapping = load(path)
    keys = mapping["order"]
    if mapping["edition"] != identity or sorted(keys) != sorted(texts):
        raise ValueError("Review edition changed")
    lookup = {"P" + str(i+1): key for i, key in enumerate(keys)}
    return lookup, [{"id": a, "text": texts[k]} for a, k in lookup.items()]


class Declined(ValueError):
    """A completed editorial rejection, separate from an invalid response."""

    def __init__(self, raw):
        super().__init__("No editorial selection. Inspect the decision")
        self.decision = unpack(raw)
        self.fingerprint = digest(raw)


def pick(run, data, name, texts):
    lookup, candidates = blind(run, name + "-chief", texts)
    task = ("Read these anonymous abstracts before seeing the evidence. Select one intact "
            "argument worth commissioning, or reject all. Do not merge them. Return JSON only "
            "with pick (exact ID or null), reader_question, expected_evidence, reason (strings).")
    raw = run.call(name + "-pick", "author_chief",
                   encode(dict(task=task, audience=data["audience"], candidates=candidates)))
    answer = unpack(raw)
    if "pick" not in answer:
        raise ValueError("Missing selection")
    if answer["pick"] is None:
        raise Declined(raw)
    if (answer["pick"] not in lookup or not all(isinstance(answer.get(k), str)
            and answer[k].strip() for k in ("reason", "reader_question", "expected_evidence"))):
        raise ValueError("Incomplete selection")
    return lookup[answer["pick"]], answer


def exercise(run, excerpts, exemplar):
    """Predict an exemplar's lead without title/abstract before exposing its original text."""
    if not excerpts or not exemplar.get("source") or not exemplar.get("text"):
        raise ValueError("Provide source excerpts and an inspected reference abstract")
    guess = run.call("practice-predict", "author_scholar", encode(dict(
        task="Only the following result excerpts are available. Infer a possible lead and the one result you would foreground. Two sentences. Do not identify the article.",
        excerpts=excerpts)))
    return run.call("practice-compare", "author_scholar", encode(dict(
        task="Compare the prediction with the original. Give one transferable decision and a counterexample where it would mislead, in at most 70 words. Do not assume unseen text.",
        prediction=guess, original=exemplar)))


def science(run, key, role, data, text):
    task = ("Audit this abstract against all three evidence layers. Return JSON only with "
            "issues (array, empty if none). Each issue has kind (error for a false claim, "
            "boundary for a materially misleading inference, detail for an optional detail), "
            "span (verbatim substring of abstract), meaning (what inference changes and why), "
            "source (specific evidence location). No rewrites. Never require a methods detail "
            "or caveat unless it changes a stated claim. Verify counterexamples.")
    report = unpack(run.call(key, role, encode(dict(task=task, abstract=text, material=data))))
    return repairs(report, text)


def repairs(report, text):
    if not isinstance(report.get("issues"), list):
        raise ValueError("Missing issues")
    result = []
    for issue in report["issues"]:
        if (issue.get("kind") not in ("error", "boundary", "detail") or
                not all(isinstance(issue.get(k), str) and issue[k].strip()
                        for k in ("span", "meaning", "source"))):
            raise ValueError("Incomplete claim review")
        if issue["kind"] != "detail":
            if issue["span"] not in text:
                raise ValueError("Unlocated issue: " + issue["span"])
            result.append({k: issue[k] for k in ("span", "meaning", "source")})
    return result


def review(run, data, name, text):
    def read(role):
        key = name + "-" + role
        if role == "author_critic":
            task = ("What thought held your attention, where did you first stumble and what "
                    "could you lose? JSON only with three strings: retained, stumble, expendable. "
                    "Describe your experience only. No advice on scientific detail.")
            result = unpack(run.call(key, role, encode(dict(task=task, abstract=text))))
            fields = ("retained", "stumble", "expendable")
            if not all(isinstance(result.get(f), str) for f in fields):
                raise ValueError("Incomplete reader response")
            return {f: result[f] for f in fields}
        return science(run, key, role, data, text)
    reports = parallel(("author_scientist", "author_skeptic", "author_critic"), read)
    return dict(meaning=reports["author_scientist"] + reports["author_skeptic"],
                reader=reports["author_critic"])


def finish(run, data, name, text, role, decision, lesson=None):
    view = public(data)
    notes = review(run, data, name, text)
    task = ("Own this revision. Preserve or strengthen the central argument. Address material "
            "misreadings through precision or omission. Weigh the reader's experience yourself. "
            "Use a lesson only if it fits, never borrow facts or phrasing. Return ONLY the "
            "revised abstract, in the requested format.")
    revised = run.call(name + "-revision", role, encode(dict(
        task=task, original=text, material=view, feedback=notes, lesson=lesson)))
    def check(which):
        if which == "science":
            return science(run, name + "-verify", "author_scientist", data, revised)
        if which == "memo":
            task = ("Give a separate editorial note on your revised draft. Identify the decisive "
                    "source location, strongest rival lead you discarded and why, likeliest "
                    "misreading, and one choice about the lesson. Maximum 110 words.")
            return run.call(name + "-memo", role, encode(dict(
                task=task, abstract=revised, material=view, lesson=lesson)))
        task = ("Revisit the anonymous winner against the manuscript. Does the body deliver "
                "the expected evidence? Decide ready (fits the paper), reposition (needs "
                "changes to framing or figure order), or revise (unsupported promise). "
                "JSON only: status, reason, evidence_location (strings). Do not rewrite.")
        finding = unpack(run.call(name + "-alignment", "author_chief", encode(dict(
            task=task, abstract=revised, initial_read=decision, material=data))))
        if (finding.get("status") not in ("ready", "reposition", "revise") or
                not all(isinstance(finding.get(k), str) and finding[k].strip()
                        for k in ("reason", "evidence_location"))):
            raise ValueError("Incomplete editorial decision")
        return finding
    result = parallel(("science", "alignment", "memo"), check)
    status = "revise" if result["science"] else result["alignment"]["status"]
    result.update(abstract=revised, status=status, original=text, feedback=notes)
    path = run.root / "private" / (name + "-result.json")
    if path.exists():
        if load(path) != result:
            raise ValueError("Changed manuscript or review")
    elif run.authorized:
        save(path, result)
    else:
        raise ValueError("Missing editorial record")
    return result


def legacy_main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("material", type=Path)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--retell", action="store_true",
                        help="Separate exploratory manuscript and independent factual check")
    parser.add_argument("--practice", type=Path, help="Inspected excerpts and original abstract")
    parser.add_argument("--cases", nargs=3, metavar=("DIRECTORY", "GENRE", "ISSUE"))
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--authorized", action="store_true", help="Use both authenticated CLIs")
    mode.add_argument("--replay", action="store_true", help="Verify existing calls offline")
    args = parser.parse_args()
    data = load(args.material)
    view = public(data)
    if args.retell and (args.practice or args.cases):
        parser.error("The isolated retelling exercise uses only the supplied scientific material")
    lesson = {}
    if args.cases:
        from author_cases import recall
        directory, genre, issue = args.cases
        lesson["author_decisions"] = list(recall(Path(directory), genre, issue))
    example = load(args.practice) if args.practice else None
    if example is not None and (not isinstance(example.get("excerpts"), list)
            or not example["excerpts"] or not example.get("original", {}).get("text")
            or not example["original"].get("source")):
        raise ValueError("Expected anonymized excerpts and inspected original with source and text")
    if not args.authorized and not args.replay:
        print(encode(dict(preview=view, authors=["storyteller"] if args.retell else AUTHORS, practice=bool(example),
                          cases=len(lesson.get("author_decisions", [])))))
        return
    if args.authorized:
        args.directory.mkdir(mode=0o700, parents=True, exist_ok=True)
    run = Sessions(args.directory, authorized=args.authorized)
    if args.retell:
        text = retell(run, data, "probe")
        issues = science(run, "probe-verify", "author_scientist", data, text)
        print(encode(dict(status="revise" if issues else "exploratory", abstract=text, issues=issues)))
        return
    texts = drafts(run, data)
    try:
        winner, decision = pick(run, data, "paper", texts)
    except Declined as exc:
        print(encode(dict(status="declined", decision=exc.decision)))
        return
    if example:
        lesson["practice"] = exercise(run, example["excerpts"], example["original"])
    result = finish(run, data, "paper", texts[winner], AUTHORS[int(winner)], decision, lesson)
    print(encode(dict(status=result["status"], abstract=result["abstract"],
                      record=str(run.root / "private" / "paper-result.json"))))


def retell(run, data, name="paper", role="storyteller"):
    """Exploratory two-pass composition. The second session sees a single chosen test."""
    view = public(data)
    task = ("What would you want a colleague to explain at the board the next day? Pick ONE "
            "discovery and ONE decisive test. Make the physical explanation intuitive. "
            "Write private notes, not prose. JSON only with nonempty strings: question, "
            "idea, test (one comparison, source location, numerical support), conditions "
            "(scope and exceptions essential for that comparison), discard (what else you "
            "chose to leave out and why). No survey of results. Keep the notes under 170 words.")
    card = unpack(run.call(name + "-choice", role, encode(dict(task=task, material=view))))
    fields = ("question", "idea", "test", "conditions")
    if not all(isinstance(card.get(k), str) and card[k].strip() for k in (*fields, "discard")):
        raise ValueError("Incomplete editorial choice")
    task = ("Write your abstract from these notes. Make a colleague see the physical reason "
            "behind one surprising comparison. Spend words on the reasoning. Give the one "
            "piece of evidence that earns the conclusion and keep essential exceptions. "
            "You can finish far below the ceiling. Never mention notes or locations. "
            "Give only the abstract.")
    packet = dict(task=task, audience=data["audience"], format=data["format"],
                  question=data["question"], claim_conditions=data["claim_conditions"],
                  choice={k: card[k] for k in fields})
    return run.call(name + "-retold", role, encode(packet))


def main():
    import sys
    if "--legacy" in sys.argv or "--retell" in sys.argv:
        if "--legacy" in sys.argv:
            sys.argv.remove("--legacy")
        legacy_main()
    else:
        from collaborate import main as write
        write()


if __name__ == "__main__":
    main()
