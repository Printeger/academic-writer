"""Check the host's separate editorial example. Never supply this text to trial authors."""
import argparse
from pilot_calls import Sessions, Pilot
from iap_authors import materials
from authorship import parallel, science


def verify(run, edition):
    data = materials(run.source, "open")
    text = (run.root / (edition + ".txt")).read_text().strip()
    return parallel(["author_scientist", "author_skeptic"],
                    lambda role: science(run, edition+"-"+role, role, data, text))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root")
    parser.add_argument("--authorized", action="store_true")
    args = parser.parse_args()
    run = Sessions(args.root, authorized=args.authorized)
    run.source = Pilot(args.root).source
    for edition in ("reference", "reference-revised"):
        print(edition, verify(run, edition))
