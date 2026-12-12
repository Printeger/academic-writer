#!/usr/bin/env python3
"""Read-only visual dependency checks. Inspect the actual art before recording a digest."""
import argparse
import base64
import hashlib
import json
from pathlib import Path
import sys
from urllib.parse import unquote_to_bytes
import xml.etree.ElementTree as ET
import zlib

sys.dont_write_bytecode = True
from paper import DIR, clean, digest, local, require


MARKER = "Synthetic placeholder — replace"
STAGES = ("preview", "edit", "final")


def fingerprint(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def inspect_drawio(path):
    require(path.name.lower().endswith((".drawio", ".drawio.xml")), "expected a Draw.io source")
    try:
        document = ET.parse(path).getroot()
    except ET.ParseError as exc:
        raise ValueError("invalid Draw.io XML") from exc
    require(document.tag in ("mxGraphModel", "mxfile"), "expected a Draw.io document")
    for diagram in document.iter("diagram"):
        payload = (diagram.text or "").strip()
        if not payload:
            continue
        try:
            # Draw.io stores URL-encoded XML in raw DEFLATE. Bound expansion before parsing.
            decoder = zlib.decompressobj(-zlib.MAX_WBITS)
            raw = decoder.decompress(base64.b64decode(payload, validate=True), 16 * 1024 * 1024)
            require(decoder.eof and not decoder.unused_data, "invalid or oversized diagram")
            diagram.append(ET.fromstring(unquote_to_bytes(raw)))
        except (ValueError, zlib.error, ET.ParseError) as exc:
            raise ValueError("invalid compressed Draw.io page, export as uncompressed XML") from exc
    require(any((cell.get("vertex") == "1" or cell.get("edge") == "1")
                and "image=" not in cell.get("style", "")
                and "shape=image" not in cell.get("style", "")
                for cell in document.iter("mxCell")), "no editable non-image graph elements")


def inspect(row, root, stage, files):
    errors, warnings, hashes = [], [], {}
    kind = row.get("kind")
    preview = row.get("preview")
    illustrated = kind == "concept" or (kind == "setup" and row.get("production") == "illustration")

    def asset(name, label):
        try:
            require(clean(name), "missing file")
            path = local(root, name)
            require(path.stat().st_size > 0, "empty file")
            files.add(str(path))
            if name not in hashes:
                hashes[name] = digest(path)
            return path
        except (OSError, ValueError) as exc:
            errors.append(label + ": " + str(exc))

    def expect(ok, message):
        if not ok:
            errors.append(message)

    def required(key):
        expect(clean(row.get(key)), "missing " + key)

    expect(kind in ("concept", "setup", "evidence"), "invalid kind")
    asset(row.get("source"), "source")
    inputs = row.get("inputs", [])
    require(isinstance(inputs, list), "inputs must be an array of paths")
    for item in inputs:
        asset(item, "input")
    if kind == "setup":
        expect(row.get("production") in ("photo", "cad", "simulation", "illustration"),
               "declare setup production")
    if kind == "evidence":
        expect(row.get("production") in ("plot", "extraction"), "use reproducible plotting or faithful extraction")
        asset(row.get("editable"), "plot script or extraction record")

    selected = None
    if illustrated:
        if not clean(row.get("reference")):
            required("reference_gap")
            warnings.append("No inspected exemplar. Resolve the stated gap where possible.")
        purpose = row.get("purpose")
        expect(purpose in ("teaser", "overview", "innovation", "support"), "declare visual purpose")
        choices = row.get("candidates", [])
        require(isinstance(choices, list), "candidates must be an array")
        expect(len(choices) >= (1 if purpose == "support" else 2), "insufficient candidate compositions")
        seen = set()
        for idx, choice in enumerate(choices, 1):
            require(isinstance(choice, dict), "invalid candidate")
            label = f"candidate {idx}"
            layout = choice.get("layout")
            expect(clean(layout) and clean(choice.get("renderer")), label + " needs layout and renderer")
            image = choice.get("preview")
            if asset(image, label + " preview") and image == preview:
                selected = choice
            prompt = choice.get("prompt")
            asset(prompt, label + " prompt")
            for field, key in (("layout", " ".join(str(layout).casefold().split())),
                               ("prompt", hashes.get(prompt) if isinstance(prompt, str) else None),
                               ("preview", hashes.get(image) if isinstance(image, str) else None)):
                expect((field, key) not in seen, label + " duplicates " + field)
                seen.add((field, key))
            expect(choice.get("synthetic") in ("none", "placeholder", "illustration"),
                   label + " needs synthetic status")
            if choice.get("synthetic") == "placeholder":
                expect(choice.get("marker") == MARKER, label + " requires visible " + MARKER)
        expect(selected, "preview must select a candidate")
        if asset(row.get("preview_page"), "preview_page") and selected:
            expect(hashes[row["preview_page"]] != hashes[preview], "inspect the preview in its working page")
    else:
        expect(not any(row.get(k) for k in ("preview", "candidates", "prompt", "renderer")),
               "keep generated art out of evidence and real setup assets")
        expect(row.get("synthetic") == "none", "real setup and evidence require synthetic=none")
        asset(row.get("final"), "final")

    # Separate records allow an editor to trace which version each peer inspected.
    reviews = row.get("reviews", {})
    require(isinstance(reviews, dict), "reviews must map roles to review files")
    notes = set()
    for role in ("visualist", "scientist", "editor"):
        note = reviews.get(role)
        if asset(note, role + " review"):
            expect(hashes[note] not in notes, "use distinct review records for each role")
            notes.add(hashes[note])
    required("review")
    expect(row.get("decision") == "accept", "resolve review objections before advancing")
    keys = ("id", "kind", "production", "purpose", "reference", "reference_gap", "source",
            "inputs", "candidates", "preview", "preview_page", "review", "reviews", "decision")
    if not illustrated:
        keys += ("editable", "final", "synthetic")
    review_sha = fingerprint([{k: row.get(k) for k in keys}, hashes])
    expect(row.get("review_sha256") == review_sha, "missing or stale review_sha256")

    preview_sha = hashes.get(preview) if selected else None
    prefix = f"approved {preview} | "
    decision = row.get("approval")
    approved = bool(preview_sha and row.get("approval_sha256") == preview_sha
                    and isinstance(decision, str) and decision.startswith(prefix)
                    and clean(decision[len(prefix):]))
    if illustrated and (stage != "preview" or row.get("editable") or row.get("final")):
        expect(approved, "missing or stale author approval for the exact preview")
    can_edit = bool(illustrated and approved and not errors)
    render_sha = None
    if stage == "final":
        synthetic = row.get("synthetic")
        expect(synthetic in ("none", "illustration"), "Synthetic placeholder — replace before delivery")
        if illustrated:
            source = asset(row.get("editable"), "editable")
            if source:
                try:
                    inspect_drawio(source)
                except (OSError, ValueError) as exc:
                    errors.append(str(exc))
            if asset(row.get("final"), "final"):
                expect(hashes[row["final"]] != preview_sha, "do not reuse preview as final art")
            if selected and selected.get("synthetic") == "placeholder":
                replacement = row.get("replacement")
                if asset(replacement, "authentic photo replacement"):
                    expect(hashes[replacement] != preview_sha, "replacement is the same placeholder")
                required("rights")
            if synthetic == "illustration":
                required("disclosure")
                required("policy")
        if asset(row.get("page"), "page") and isinstance(row.get("final"), str):
            expect(hashes[row["page"]] != hashes.get(row["final"]), "inspect the final art in its manuscript page")
        required("render_check")
        render_keys = ("editable", "final", "page", "render_check", "synthetic", "replacement",
                       "rights", "policy", "disclosure", "approval", "approval_sha256")
        render_sha = fingerprint([review_sha, {k: row.get(k) for k in render_keys}, hashes])
        expect(row.get("render_sha256") == render_sha, "missing or stale render_sha256")
    return dict(id=row["id"], kind=kind, final=row.get("final"), editable_allowed=can_edit,
                preview_sha256=preview_sha, review_sha256=review_sha, render_sha256=render_sha,
                errors=errors, warnings=warnings)


def check(path, root=None, stage="final", figure_id=None):
    """Check declared entries only. Paths are project-relative. No role or approval is synthesized."""
    errors, warnings, figures, files = [], [], [], set()
    try:
        require(stage in STAGES, "invalid figure stage")
        path = Path(path)
        if root is None:
            path = path.absolute()
            root = path.parent.parent if path.parent.name == DIR else path.parent
        root = Path(root).resolve(strict=True)
        name = path.relative_to(root) if path.is_absolute() else path
        manifest = local(root, name.as_posix())
        files.add(str(manifest))
        rows = json.loads(manifest.read_text(encoding="utf-8"))
        require(isinstance(rows, list), "expected an array of figure records")
        seen = set()
        for index, row in enumerate(rows, 1):
            try:
                require(isinstance(row, dict) and clean(row.get("id")), "missing figure id")
                key = row["id"].strip().casefold()
                require(key not in seen, "duplicate figure id " + key)
                seen.add(key)
                if figure_id is not None and figure_id != row["id"]:
                    continue
                report = inspect(row, root, stage, files)
                figures.append(report)
                errors.extend(row["id"] + ": " + s for s in report["errors"])
                warnings.extend(row["id"] + ": " + s for s in report["warnings"])
            except (OSError, TypeError, ValueError) as exc:
                errors.append(f"row {index}: {exc}")
        require(figure_id is None or figures, "no matching figure")
    except (OSError, TypeError, ValueError) as exc:
        errors.append(str(exc))
    return dict(stage=stage, errors=errors, warnings=warnings, figures=figures, files=sorted(files),
                limits="Declared dependencies only. Verify authorship, decisions, data, visual quality and coverage separately.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", nargs="?", default=DIR + "/figures.json")
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--stage", choices=STAGES, default="final")
    parser.add_argument("--id", help="Inspect a single stable figure ID")
    args = parser.parse_args()
    result = check(args.manifest, args.root, args.stage, args.id)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 1 if result["errors"] else 0


if __name__ == "__main__":
    sys.exit(main())
