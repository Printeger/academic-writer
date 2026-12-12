"""Run the three actual upstream roles used by an unillustrated v0.6 chapter."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from pilot_calls import Pilot, encode
import coordinator


def prepare(pilot):
    source = pilot.source
    graph = coordinator.graph(dict(chapters={"abstract": dict(reuse=False, scientist=True,
                                                              visualist=False)}, pdf=None, records={}))
    def ask(role):
        task = graph["chapter.abstract." + role]
        brief = {"task": task["instruction"] + " For the abstract only. Advice in up to 180 words. No tools.",
                 "position": source["position"], "venue": source["venue"],
                 "material": source["exemplars"] if role == "scholar" else source["body"]}
        return pilot.call("upstream-" + role, role, encode(brief))
    with ThreadPoolExecutor(max_workers=3) as pool:
        list(pool.map(ask, ("scientist", "architect", "scholar")))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root")
    parser.add_argument("--authorized", action="store_true")
    args = parser.parse_args()
    prepare(Pilot(args.root, authorized=args.authorized))
