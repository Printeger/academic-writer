"""Prepare the IAP comparison and an incomplete-study fixture without old answers."""
import argparse
from pilot_calls import Pilot, Sessions, save, load
from iap_authors import materials
import collaborate


def inputs(previous):
    source = Pilot(previous).source
    actual = materials(source, "open")
    pending = dict(audience="Robotics researchers", format="Single English paragraph, at most 150 words.",
                   question="How can a delivery robot choose a route when people temporarily obscure its landmarks?",
                   author_facts={"design": "We propose ranking candidate routes by how long groups of pedestrians could obscure visual landmarks. We use predicted pedestrian paths and a floor plan to estimate intervals without landmark visibility.",
                                 "experiment": "We plan to compare the proposed choice with a shortest-path rule in a simulated station concourse, measuring time without a visible landmark. No outcomes have been collected."},
                   claim_conditions={"state": "Planned experiment. The method is our contribution."},
                   audit_only={"note": "Synthetic writing fixture. No experiments completed."})
    return {"iap": actual, "planned": pending}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("previous")
    parser.add_argument("root")
    parser.add_argument("name", choices=["iap","planned"])
    parser.add_argument("--authorized", action="store_true")
    args = parser.parse_args()
    material = inputs(args.previous)[args.name]
    run = Sessions(args.root, authorized=args.authorized)
    path = run.root / "material.json"
    if not path.exists() and args.authorized:
        save(path, material)
    if load(path) != material:
        raise ValueError("Changed materials")
    print(collaborate.compose(run, material, args.name=="planned")["author"])
