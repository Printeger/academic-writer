"""Preview a bounded section-author request, or run an explicitly authorized AGY call."""
import argparse
import json
from pathlib import Path

import agy_text
import routing

SKILL = Path(__file__).resolve().parents[1]


def check(value, schema, path="brief"):
    """Validate the closed object, nonempty array and nonblank text types in this schema."""
    kind = schema["type"]
    if kind == "object":
        if not isinstance(value, dict) or set(value) != set(schema["required"]):
            raise ValueError("Missing or unexpected field at " + path)
        for key, child in schema["properties"].items():
            check(value[key], child, path + "." + key)
    elif kind == "array":
        if not isinstance(value, list) or len(value) < schema["minItems"]:
            raise ValueError("Empty or invalid list at " + path)
        for item in value:
            check(item, schema["items"], path + "[]")
    elif kind != "string" or not isinstance(value, str) or not value.strip() or "\0" in value:
        raise ValueError("Expected nonblank text at " + path)


def validate(data):
    check(data, json.loads((SKILL / "assets/abstract-brief.schema.json").read_text()))
    for group in ("claims", "evidence", "boundaries"):
        ids = {item["id"] for item in data[group]}
        if len(ids) != len(data[group]):
            raise ValueError("Duplicate ID in " + group)
        if group != "claims":
            refs = {ref for claim in data["claims"] for ref in claim[group]}
            if refs != ids:
                raise ValueError("Missing or unlinked " + group)


def compose(data, *, draft=None, feedback=None):
    validate(data)
    packet = {"task": "Write the abstract only. No headings, markdown, notes or citations.",
              "material": data}
    if draft is not None or feedback is not None:
        if not all(isinstance(v, str) and v.strip() for v in (draft, feedback)):
            raise ValueError("Revision requires both draft and review")
        packet.update(task="Revise this abstract once. Return only the clean abstract.",
                      draft=draft, review=feedback)
    return json.dumps(packet, ensure_ascii=False, sort_keys=True)


def author_request(packet):
    return (SKILL / "references/abstract-writer.md").read_text() + "\n" + packet


def editor_request(data):
    validate(data)
    return json.dumps({"task": "Judge this brief for scope and emphasis in at most 130 words. "
                       "Name one costly omission and one dispensable detail. No draft prose.",
                       "material": data}, ensure_ascii=False, sort_keys=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("brief", type=Path)
    parser.add_argument("--draft", type=Path)
    parser.add_argument("--review", type=Path)
    parser.add_argument("--model")
    parser.add_argument("--editor", action="store_true", help="Scientific framing only, no drafting")
    parser.add_argument("--authorized", action="store_true", help="Send this material to AGY")
    args = parser.parse_args()
    data = json.loads(args.brief.read_text())
    if args.editor:
        if args.draft or args.review:
            parser.error("Section revisions belong to the author")
        job = ("chief_editor", "main", args.model, editor_request(data))
    else:
        packet = compose(data, draft=args.draft and args.draft.read_text(),
                         feedback=args.review and args.review.read_text())
        job = ("abstract_writer", "main", args.model, author_request(packet))
    if args.authorized:
        receipt, output = agy_text.execute(*job, authorized=True)
        result = {"receipt": receipt, "output": output}
    else:
        result = {"preview": routing.request(*job)}
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
