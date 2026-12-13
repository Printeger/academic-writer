"""Author-led composition. No scientific panel or approval stages."""
import argparse
import re
from pathlib import Path

from author_calls import Sessions, encode, load, save
from authorship import blind, parallel, public, unpack

AUTHORS = ("discovery_author", "invention_author", "narrative_author")
VOICE = ("Write as a confident first author. Help our audience appreciate one consequential "
         "idea. Choose the most revealing evidence and leave secondary studies to the paper. "
         "Spend words making the underlying insight clear. Trust the supplied research. "
         "Use direct language without a ritual limitations paragraph. Respect the chosen "
         "question. Never add unprovided experiments, results, quotations or citations. ")
PLAN = ("This is a planned experiment. Write the motivation, contribution and experimental "
        "purpose now. No completed outcomes. Place any missing result outside the prose.")


def strings(data, keys):
    if not isinstance(data, dict) or not all(isinstance(data.get(k), str) and data[k].strip()
                                             for k in keys):
        raise ValueError("Incomplete response: expected " + ", ".join(keys))
    return {k: data[k].strip() for k in keys}


def first(run, material, planned):
    task = VOICE + ("First state your writing intention in one private sentence. Then write "
                    "a complete abstract. JSON only with two string fields, intent and abstract. ")
    if planned:
        task += PLAN
    packet = encode(dict(task=task, material=public(material)))
    def create(role):
        return strings(unpack(run.call("draft-"+role, role, packet)), ("intent", "abstract"))
    return parallel(AUTHORS, create)


def choose(run, material, drafts):
    texts = {role: row["abstract"] for role, row in drafts.items()}
    lookup, entries = blind(run, "commission", texts)
    task = ("Which one complete argument would most excite this audience? Choose exactly one "
            "even if it needs work. Return JSON only with string fields pick (exact anonymous "
            "ID), reason (the idea worth keeping), strengthen (how to make it clearer), "
            "leave_out (what belongs in the paper). Keep your note under 100 words. "
            "No merging, rewrites, peer review or requests for further evidence.")
    raw = run.call("commission", "corresponding_author", encode(dict(
        task=task, candidates=entries, audience=material["audience"], question=material["question"])))
    decision = strings(unpack(raw), ("pick", "reason", "strengthen", "leave_out"))
    if decision["pick"] not in lookup:
        raise ValueError("Unknown anonymous draft")
    return lookup[decision["pick"]], decision


def compose(run, material, planned=False, lesson=None, reader=False):
    drafts = first(run, material, planned)
    role, decision = choose(run, material, drafts)
    chosen = drafts[role]
    note = None
    if reader:
        note = run.call("reading", "author_critic", encode(dict(
            task="What stayed with you? Where did you pause? Which figure do you want to see? "
                 "Only reading impressions, no edits.", abstract=chosen["abstract"])))
    task = VOICE + ("This is your own draft. Keep your original purpose in view. Use the "
                    "corresponding author's advice where it helps. Make the heart of your idea "
                    "easier to grasp. Decide what to keep. Return only the revised abstract. ")
    if planned:
        task += PLAN
    revised = run.call("compose", role, encode(dict(
        task=task, original=chosen, material=public(material), mentor=decision,
        optional_lesson=lesson, impression=note)))
    return dict(author=role, intent=chosen["intent"], decision=decision, abstract=revised)


def copycheck(run, material, text, planned=False, references=None):
    sources = dict(material["author_facts"])
    for k, v in material["audit_only"].items():
        if v not in sources.values():
            sources["notes/"+k] = v
    if references:
        if not isinstance(references, dict) or any(not isinstance(v, str) for v in references.values()):
            raise ValueError("Supply a mapping of citation identifiers to inspected publication records")
        sources.update({"literature/"+k: v for k, v in references.items()})
    task = ("Light copy check ONLY against supplied records. Trust the author's contributions. "
            "Find definite invented empirical facts, invented or misattributed citations, changed "
            "numbers/units/populations, simulation presented as physical deployment or planned tests "
            "presented as completed. Unavailable references are unverified, not fabricated. "
            "Ignore scientific opinions, scope preferences, interpretations, style, missing details "
            "and requests for more experiments. Do not weaken valid positive conclusions. "
            "Return JSON only with key edits, an array (empty if clean). Each item: kind (citation, "
            "unverified, invented, measurement, environment or status), span (unique exact substring "
            "of draft), source (exact key in sources or 'missing'), evidence (short verbatim substring "
            "from that source or 'missing'), replacement (local factual correction only, no hedge; "
            "empty for missing evidence), reason (brief). No additions or global rewrite.")
    report = unpack(run.call("source-check", "source_scholar", encode(dict(
        task=task, draft=text, planned=planned, sources=sources))))
    return correct(text, sources, report)


def correct(text, sources, report):
    if not isinstance(report.get("edits"), list):
        raise ValueError("Expected a list of copy edits")
    applied, notes, patches = [], [], []
    for item in report["edits"]:
        fields = strings(item, ("kind","span","source","evidence","reason"))
        kind, span = fields["kind"], fields["span"]
        replacement = item.get("replacement")
        if kind not in ("citation","unverified","invented","measurement","environment","status"):
            raise ValueError("Outside copy check scope")
        # Remove only a complete generated sentence, never an isolated number,
        # an unverified reference, or language already supplied by the author.
        if (replacement == "" and kind in ("invented", "citation")
                and text.count(span) == 1 and span.endswith((".", "!", "?", "。", "！", "？"))
                and not re.search(r"[.!?]\s|[。！？]", span[:-1])
                and not any(span in source for source in sources.values())
                and (kind == "invented" or (fields["source"] in sources and
                     fields["evidence"] in sources[fields["source"]]))):
            start = text.index(span)
            if not start or text[:start].rstrip().endswith((".", "!", "?", "。", "！", "？")):
                end = start + len(span)
                if end < len(text) and text[end] == " ":
                    end += 1
                if text[:start].strip() or text[end:].strip():
                    if not any(start < b and end > a for a,b,_ in patches):
                        patches.append((start,end,""))
                        applied.append(item)
                        continue
        if (kind == "unverified" or text.count(span) != 1 or not isinstance(replacement, str)
                or not replacement.strip() or fields["source"] not in sources
                or fields["evidence"] not in sources[fields["source"]]
                or fields["evidence"] == "missing" or replacement == span):
            notes.append(item)
            continue
        start = text.index(span)
        end = start + len(span)
        if any(start < b and end > a for a,b,_ in patches):
            notes.append(item)
            continue
        patches.append((start,end,replacement))
        applied.append(item)
    for a,b,replace in sorted(patches, reverse=True):
        text = text[:a]+replace+text[b:]
    return dict(abstract=text.strip(), corrections=applied, notes=notes)


def complete(run, material, planned=False, lesson=None, reader=False, references=None):
    row = compose(run, material, planned, lesson, reader)
    raw = row.pop("abstract")
    checked = copycheck(run, material, raw, planned, references)
    result = dict(row, **checked, original_revision=raw, planned=planned,
                  status="draft" if planned or checked["notes"] else "written")
    path = run.root / "writing.json"
    if not path.exists() and run.authorized:
        save(path, result)
    if load(path) != result:
        raise ValueError("Changed writing edition")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("material", type=Path)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--planned", action="store_true")
    parser.add_argument("--reader", action="store_true")
    parser.add_argument("--references", type=Path)
    parser.add_argument("--practice", type=Path)
    parser.add_argument("--cases", nargs=3, metavar=("DIRECTORY","GENRE","ISSUE"))
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--authorized", action="store_true")
    mode.add_argument("--replay", action="store_true")
    args = parser.parse_args()
    material = load(args.material)
    view = public(material)
    references = load(args.references) if args.references else None
    example = load(args.practice) if args.practice else None
    lesson = {}
    if args.cases:
        from author_cases import recall
        folder,genre,issue = args.cases
        lesson["cases"] = list(recall(Path(folder),genre,issue))
    if not args.authorized and not args.replay:
        print(encode(dict(preview=view, authors=AUTHORS, planned=args.planned,
                          reader=args.reader, referenced=bool(references))))
        return
    if args.authorized:
        args.directory.mkdir(parents=True, mode=0o700, exist_ok=True)
    run = Sessions(args.directory, authorized=args.authorized)
    if example:
        from authorship import exercise
        first(run, material, args.planned)
        lesson["practice"] = exercise(run, example["excerpts"], example["original"])
    result = complete(run, material, args.planned, lesson or None, args.reader, references)
    print(encode(dict(status=result["status"], abstract=result["abstract"], notes=result["notes"],
                      record=str(run.root/"writing.json"))))


if __name__ == "__main__":
    main()
