"""Store a real author decision separately from anonymous model scores."""
import argparse
from pathlib import Path
from author_calls import digest, encode, load, save

FIELDS = {"genre", "issue", "original", "revision", "reason", "misreading", "exception", "feedback"}


def checked(case):
    if (not isinstance(case, dict) or set(case) != FIELDS or
            not all(isinstance(v, str) and v.strip() for v in case.values())):
        raise ValueError("Incomplete human decision. Expected " + ", ".join(sorted(FIELDS)))
    return case


def remember(directory, case, confirmed=False):
    if confirmed is not True:
        raise ValueError("A real author decision must be confirmed")
    path = directory / (digest(encode(checked(case))) + ".json")
    if not path.exists():
        save(path, case)
    elif load(path) != case:
        raise ValueError("Changed decision")
    return path


def recall(directory, genre, issue):
    for path in sorted(directory.glob("*.json")):
        case = checked(load(path))
        if digest(encode(case)) != path.stem:
            raise ValueError("Changed case")
        if case["genre"] == genre and case["issue"] == issue:
            yield case


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("case", type=Path)
    parser.add_argument("--confirmed", action="store_true")
    args = parser.parse_args()
    print(remember(args.directory, load(args.case), args.confirmed))
