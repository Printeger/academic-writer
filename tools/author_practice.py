"""Extract the three caption excerpts used in the blinded literature exercise."""
import argparse
from pilot_calls import Pilot, Sessions, digest, load, save
import authorship


def practice(run, source):
    text = (run.root / "song.txt").read_text()
    if digest(text) != '290daf2b134959b4c83ee6297d239fc2a7dbec4fbe318a29c22c48abdb5467d8':
        raise ValueError("Exemplar PDF extraction changed")
    lines = text.split("\n")
    excerpts = [" ".join(lines[a-1:b]) for a,b in ((169,172),(262,266),(380,385))]
    if not all(t.startswith("Fig. ") for t in excerpts):
        raise ValueError("Missing figure captions")
    exemplar = next(x for x in source["exemplars"] if x["source"].endswith("2310.10943"))
    return authorship.exercise(run, excerpts, exemplar)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root")
    parser.add_argument("--authorized", action="store_true")
    args = parser.parse_args()
    run = Sessions(args.root, authorized=args.authorized)
    print(practice(run, Pilot(args.root).source))
