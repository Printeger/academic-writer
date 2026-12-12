"""Three rotated blocks with one revision each. Successful calls are reusable."""
import argparse
import json
from concurrent.futures import ThreadPoolExecutor
from pilot_calls import Pilot, encode, load, save
import abstract_writer
import coordinator

ORDER = ("ABC", "BCA", "CAB")
KEYS = [str(i) + arm for i, block in enumerate(ORDER, 1) for arm in block]


def iap_brief(source):
    data = {k: source[k] for k in ("position", "venue", "audience", "voice", "exemplars")}
    data["claims"] = [
        dict(id="route", meaning="Route ranking forecasts spatial variation in positioning risk from a map available before entry and satellite orbits.",
             evidence=["design", "branch"], boundaries=["scope", "stop"]),
        dict(id="estimation", meaning="Five-epoch rejection of faulty satellite ranging measurements addresses position error along a selected route.",
             evidence=["design", "same", "corridor"], boundaries=["scope", "stop"])]

    def evidence(key, loc, fact):
        return dict(id=key, source=source["revision"] + " " + loc, finding=fact)

    data["evidence"] = [
        evidence("design", "Methods 53,194,259 and Results 106",
                 "A straight corridor has parallel walls and overhead canopy occlusion. A longer bypass offers open sky and varied surface orientations. Cross route guidance on/off with legacy single-epoch or five-epoch measurement exclusion in each matched seed."),
        evidence("branch", "Results 108",
                 "Guided: 10/10 took bypass. Unguided: 10/10 took corridor. This held with either exclusion method."),
        evidence("same", "Results 110",
                 "On the same bypass branch, median of five run-mean global 3D position errors per method fell from 3.730 m with legacy exclusion to 0.532 m with five-epoch exclusion. Branch matched, trajectories not asserted identical."),
        evidence("corridor", "Results 110",
                 "Without guidance, five-epoch exclusion kept run-mean position errors at 0.465 to 0.708 m across five seeds inside the corridor.")]
    data["boundaries"] = [
        dict(id="scope", condition="Required: one simulated fork, five matched seeds (one development and four formal). No real-world route trial. No universal reliability or sensor-specific causal explanation."),
        dict(id="stop", condition="Required: only 7 of 20 runs met independent stopping criterion despite all 20 controller arrivals. Local drift mattered. Five seconds within 0.30 m with speed criterion. No mission completion or confirmed travel time benefit. Results 114.")]
    abstract_writer.validate(data)
    return data


def write(pilot, key, data, stage):
    arm = key[-1]
    role = "abstract_writer" if arm == "C" else "editor"

    def previous(label):
        return load(pilot.root / "calls" / (label + ".json"))["output"].strip()

    if stage == "draft":
        packet = abstract_writer.compose(data)
        if arm == "A":
            graph = coordinator.graph(dict(chapters={"abstract": dict(reuse=False, scientist=True,
                                                                      visualist=False)}, pdf=None, records={}))
            node = graph["chapter.abstract.write"]
            advisory = {k: previous("upstream-" + k.split(".")[-1]) for k in node["share"]}
            packet = encode(dict(task=node["instruction"] + " " + json.loads(packet)["task"],
                                 assignment="chapter.abstract.write", advisory=advisory,
                                 material=dict(plan=data["position"], voice=data["voice"],
                                               evidence=pilot.source["body"], style=data["exemplars"],
                                               **{"context:abstract": [data["audience"], data["venue"]]})))
    else:
        draft = previous(key + "-draft")
        if stage == "critic":
            return pilot.call(key + "-critic", "editor",
                              "Read this abstract once. No tools. Give concise reader feedback in 90 words.\n" + draft,
                              "copyedit")
        if stage == "check":
            return pilot.call(key + "-check", "scientist", encode(dict(
                task="No tools. Check the abstract against the source, especially scope, metric and stops. Give only necessary factual corrections in 100 words. Do not broaden the paper.",
                abstract=draft, body=pilot.source["body"])))
        feedback = encode({k: previous(key + "-" + k) for k in ("critic", "check")})
        packet = abstract_writer.compose(data, draft=draft, feedback=feedback)
        if arm == "A":
            packet = encode(dict(task="Resolve material findings. Return only the clean revised abstract.",
                                 draft=draft, voice=data["voice"], style=data["exemplars"],
                                 venue=data["venue"], advisory=feedback))
    if arm == "C":
        packet = abstract_writer.author_request(packet)
    return pilot.call(key + "-" + stage, role, packet)


def run(pilot, stage):
    data = iap_brief(pilot.source)
    path = pilot.root / "brief.json"
    if not path.exists():
        save(path, data)
    if load(path) != data:
        raise ValueError("Brief changed")
    with ThreadPoolExecutor(max_workers=3) as pool:
        list(pool.map(lambda key: write(pilot, key, data, stage), KEYS))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root")
    parser.add_argument("stage", choices=["draft", "critic", "check", "final"])
    parser.add_argument("--authorized", action="store_true")
    args = parser.parse_args()
    run(Pilot(args.root, authorized=args.authorized), args.stage)
