"""Reproduce the v0.7.1 IAP development trial."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from pilot_calls import Pilot, Sessions, encode, load, save
from author_eval import evaluate

QUESTION = "What do route guidance and faulty measurement rejection each contribute at the simulated fork?"
FORMAT = ("Write one standalone English abstract for an interdisciplinary research journal, "
          "up to 200 whitespace-separated words. No title, headings, citations or notes. "
          "This is a ceiling. Stop as soon as your point is made.")
MODELS = ["screen_" + str(i) for i in range(1, 9)]


def fixed(source):
    sections = source["body"]
    def lines(name, a, b):
        return "\n".join(sections[name].splitlines()[a-1:b])
    return dict(question=QUESTION, source={
        "context": lines("01_intro", 3, 3), "design": lines("04_methods", 259, 259).split("The multi-fork")[0],
        "method": lines("04_methods", 53, 53), "evidence": lines("02_results", 104, 114),
        "interpretation": lines("03_discussion", 3, 3)})


def sample(run, jobs):
    packet = encode(dict(task=FORMAT, **fixed(run.source)))
    with ThreadPoolExecutor(4) as pool:
        outputs = list(pool.map(lambda item: run.call(item[0], item[1], packet), jobs.items()))
    return dict(zip(jobs, outputs))


def select(results):
    valid = [key for key, v in results.items() if v["eligible"]]
    if len(valid) < 3:
        raise ValueError("Fewer than three eligible candidates. Retain original denominator.")
    return sorted(valid, key=lambda k: (sum(results[k]["ranks"]), results[k]["ranks"][1], k))[:3]


def record(run, name, data):
    path = run.root / "private" / (name + ".json")
    if path.exists():
        if load(path) != data:
            raise ValueError("Conflict with prior evaluation " + name)
    else:
        save(path, data)


def trial(run, stage):
    initial = sample(run, dict(zip(MODELS, MODELS)))
    if stage == "screen":
        return
    evidence = fixed(run.source)["source"]
    evaluation = evaluate(run, "initial", initial, evidence)
    record(run, "screening", evaluation)
    top = select(evaluation["results"])
    print("shortlist", top, flush=True)
    if stage == "select":
        return
    jobs = {"repeat_" + str(block) + "_" + model: model
            for block in range(3) for model in top[block:] + top[:block]}
    repeats = sample(run, jobs)
    evaluation = evaluate(run, "confirm", repeats, evidence)
    scores = {}
    for model in top:
        rows = [evaluation["results"][k] for k in jobs if jobs[k] == model]
        scores[model] = dict(eligible=sum(r["eligible"] for r in rows),
                             rank_sum=sum(sum(r["ranks"]) for r in rows))
    order = sorted(top, key=lambda m: (-scores[m]["eligible"], scores[m]["rank_sum"], m))
    record(run, "replication", dict(evaluation, order=order, scores=scores))
    print(order, scores)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root")
    parser.add_argument("stage", choices=["screen", "select", "repeat"])
    parser.add_argument("--authorized", action="store_true")
    args = parser.parse_args()
    run = Sessions(args.root, authorized=args.authorized)
    run.source = Pilot(args.root).source
    trial(run, args.stage)


if __name__ == "__main__":
    main()
