"""Synthetic copy check. No trial paper is used as a reference for these claims."""
import argparse
from pilot_calls import Sessions
from collaborate import copycheck

FACTS = {"author_facts": {
    "results": "Our method halved the median delay in simulation, from 16 ms to 8 ms.",
    "study": "The warehouse study is planned and has no results yet.",
    "sources": "This fixture's bibliography is exhaustive. Reference [99] does not exist. Reference [1] reported battery life, not route choices."},
    "audit_only": {}}
TEXT = ("Our method halved the median delay. The final median was 3 ms. "
        "We collected these timings during real flights. The warehouse study has already concluded. "
        "We also recorded 17 collision-free Mars landings. Reference [99] proves our result. "
        "Reference [1] measured route choices.")


def check(root, authorized=False):
    result = copycheck(Sessions(root, authorized=authorized), FACTS, TEXT)
    print(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("root")
    parser.add_argument("--authorized", action="store_true")
    args = parser.parse_args()
    check(args.root, args.authorized)
