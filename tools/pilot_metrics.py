"""Offline verification of the IAP pilot. No CLI dispatch or submission."""
import argparse
import collections
from pathlib import Path
from abstract_score import verified, summary
from pilot_calls import Pilot, load, encode
from write_abstracts import KEYS, iap_brief, write
from prepare_abstract import prepare


def metrics(root):
    pilot = Pilot(root)
    prepare(pilot)
    brief = iap_brief(pilot.source)
    if load(root / "brief.json") != brief:
        raise ValueError("Material drift")
    stages = {"draft": {}, "check": {}, "critic": {}, "final": {}}
    for stage, records in stages.items():
        for key in KEYS:
            path = root / "calls" / (key + "-" + stage + ".json")
            if path.exists() and "output" in load(path):
                out = write(pilot, key, brief, stage)
                records[key] = {"words": len(out.split()), "seconds": round(load(path)["seconds"], 2)}
    seen = set()
    by_route = collections.defaultdict(collections.Counter)
    for path in sorted((root / "calls").glob("*.json")):
        rec = load(path)
        if "output" not in rec:
            continue
        verified(root, path.stem)
        rc = rec["receipt"]
        if rc["session_id"] in seen:
            raise ValueError("Session reused")
        seen.add(rc["session_id"])
        route = by_route[rc["requested_model"]]
        route["calls"] += 1
        route["seconds"] += rec["seconds"]
        route["model_reported"] += int(bool(rc["reported_model"]))
        route["effort_reported"] += int(bool(rc["reported_effort"]))
        if rc.get("usage"):
            route["usage_reported"] += 1
            for field in ("input_tokens", "output_tokens"):
                route[field] += rc["usage"].get(field, 0)
    errors = sorted((root / "failures").glob("*.json"))
    return {"stages": stages, "sessions": len(seen), "routes": by_route,
            "failed_attempts": [{"task": p.name.rsplit("-", 1)[0],
                                 "seconds": round(load(p)["seconds"], 2)} for p in errors],
            "score": summary(root)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    print(encode(metrics(parser.parse_args().root)))
