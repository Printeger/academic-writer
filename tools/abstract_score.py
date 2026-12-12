"""Score blinded pilot records. Keep unavailable observations in their original denominators."""
import argparse
import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from pilot_calls import Pilot, digest, encode, load
from abstract_eval import (READERS, check_rank, check_recall, final_text, layout,
                           packet, parsed)
from write_abstracts import KEYS
import routing


def verified(root, label):
    path = root / "calls" / (label + ".json")
    rec = load(path)
    req, rc = rec["request"], rec["receipt"]
    if (digest(encode(req)) != rec["fingerprint"] or
            routing.validate(rc, req["role"], req["pass"], req["model"], req["brief"], rec["output"])
            or load(root / "sessions" / (digest(rc["session_id"]) + ".json")) != label):
        raise ValueError("Invalid call " + label)
    return rec["output"]


def reader_records(root, reader):
    groups = layout(root, reader)
    if reader == "human":
        data = load(root / "private/human-response.json")
        if data["packet"] != packet(root)["packet"]:
            raise ValueError("Human review belongs to a different edition")
        reads, votes = data["reads"], data["votes"]
    else:
        reads = {a: parsed(verified(root, "read-" + reader + "-" + a)) for g in groups for a in g}
        votes = [parsed(verified(root, "rank-" + reader + "-" + next(iter(g)))) for g in groups]
    if len(votes) != 3:
        raise ValueError("Incomplete rankings")
    pairs = {"CA": [], "CB": [], "BA": []}
    by_key = {}
    for group, vote in zip(groups, votes):
        check_rank(vote, group)
        ranks = {}
        for alias, key in group.items():
            check_recall(reads[alias])
            by_key[key] = reads[alias]
            ranks[key[-1]] = vote["ranks"][alias]
        for pair in pairs:
            x, y = map(ranks.get, pair)
            pairs[pair].append("reject" if vote["reject_all"] else
                               "win" if x < y else "tie" if x == y else "loss")
    return pairs, by_key


def audit(p, readers):
    # The independent fact reader never receives arm names, votes or preferences.
    groups = layout(p.root, "audit")

    def check_group(group):
        abstracts = {a: final_text(p.root, k) for a, k in group.items()}
        task = ("No tools. Check each anonymous abstract against the supplied manuscript. "
                "Major means a false number, wrong denominator, material overclaim, reversed "
                "effect, causal invention, or omission that changes interpretation. "
                "An unreported secondary result alone is not an error. Return ONLY a JSON object "
                "keyed by each exact alias, each value with major boolean and reason string "
                "including a locator. No Markdown.")
        answer = parsed(p.call("facts-" + next(iter(group)), "scientist",
                               encode(dict(task=task, abstracts=abstracts, body=p.source["body"]))))
        validate_audit(answer, group, "major")

    def check_reader(reader):
        _, reads = reader_records(p.root, reader)
        inputs = {a: reads[k] for g in groups for a, k in g.items()}
        task = ("No tools. Evaluate reader recall against the supplied source. Pass only if the "
                "reader distinguishes route choice from position estimation, recalls supporting "
                "evidence, recognizes simulation limits and does not imply guaranteed arrival. "
                "No need for exact numbers if faithful. Return ONLY JSON keyed by each exact "
                "alias, each value with success boolean and short reason string. No Markdown.")
        answer = parsed(p.call("score-" + reader, "scientist",
                               encode(dict(task=task, recall=inputs, body=p.source["body"]))))
        validate_audit(answer, inputs, "success")


    with ThreadPoolExecutor(max_workers=3) as pool:
        list(pool.map(check_group, groups))
        list(pool.map(check_reader, readers))


def validate_audit(answer, keys, field):
    if not isinstance(answer, dict) or set(answer) != set(keys):
        raise ValueError("Audit coverage mismatch")
    for v in answer.values():
        if (type(v[field]) is not bool or not isinstance(v["reason"], str)
                or not v["reason"].strip()):
            raise ValueError("Incomplete audit")


def decision(facts, words, human):
    if not human or set(facts) != set(KEYS) or set(words) != set(KEYS):
        return "OPEN"
    return "PASS" if (not any(facts[k] or words[k] > 200 for k in KEYS if k[-1] == "C")
                      and human["recall"]["C"] >= max(2, human["recall"]["B"])
                      and all(human["pairs"][p].count("win") >= 2 for p in ("CA", "CB"))) else "FAIL"


def summary(root):
    words, facts, results = {}, {}, {}
    missing = []
    for key in KEYS:
        record = root / "calls" / (key + "-final.json")
        if record.exists() and "output" in load(record):
            words[key] = len(final_text(root, key).split())
        else:
            missing.append(key)
    groups = layout(root, "audit")
    for group in groups:
        label = "facts-" + next(iter(group))
        if not (root / "calls" / (label + ".json")).exists():
            missing.append(label)
            continue
        verdicts = parsed(verified(root, label))
        validate_audit(verdicts, group, "major")
        facts.update({k: verdicts[a]["major"] for a, k in group.items()})
    for reader in READERS:
        try:
            pairs, _ = reader_records(root, reader)
            values = parsed(verified(root, "score-" + reader))
        except FileNotFoundError:
            missing.append(reader)
            continue
        validate_audit(values, set().union(*groups), "success")
        results[reader] = dict(pairs=pairs, recall={
            arm: sum(values[a]["success"] for group in groups for a, k in group.items() if k[-1] == arm)
            for arm in "ABC"})
    return dict(planned=9, delivered=len(words), words=words, major=facts, readers=results,
                missing=missing, decision=decision(facts, words, results.get("human")) if not missing else "OPEN")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--audit", nargs="+", choices=READERS)
    parser.add_argument("--authorized", action="store_true")
    args = parser.parse_args()
    if args.audit:
        audit(Pilot(args.root, authorized=args.authorized), args.audit)
    print(json.dumps(summary(args.root), ensure_ascii=False, indent=2))
