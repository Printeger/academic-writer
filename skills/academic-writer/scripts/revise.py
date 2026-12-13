"""Author-led revision of an existing manuscript. Preview locally by default."""
import argparse
from collections import defaultdict
from pathlib import Path
import re

from author_calls import Sessions, encode, load, save
from authorship import parallel

WRITERS = ("discovery_author", "invention_author", "narrative_author")
ACTIONS = {"KEEP", "REFINE", "REWRITE", "MOVE", "MERGE", "INSERT"}


def freeze(root, spec):
    """Only explicit files and inclusive line ranges may enter the text brief."""
    root = Path(root).resolve(strict=True)
    if not spec["goal"].strip() or not spec["targets"]:
        raise ValueError("Describe the revision and identify the passages")
    files, context, targets = {}, {}, {}
    for name, bounds in spec["read"].items():
        path = root / name
        if (path.resolve(strict=True) != path or not path.is_relative_to(root)
                or Path(name).is_absolute() or Path(name).as_posix() != name or path.suffix not in {".tex", ".md", ".txt"}):
            raise ValueError("Use local manuscript paths")
        lines = path.read_text(encoding="utf8").splitlines()
        start, end = bounds or [1, len(lines)]
        if not 1 <= start <= end <= len(lines):
            raise ValueError("Invalid context range " + name)
        files[name] = (lines, start, end)
        context[name] = "\n".join(lines[start-1:end])
    used = set()
    for key, row in spec["targets"].items():
        if not re.fullmatch(r"[a-zA-Z][a-zA-Z0-9_-]*", key):
            raise ValueError("Invalid target ID")
        name, start, end, writer, action = row
        if name not in files:
            raise ValueError("Target missing from reading list")
        lines, lo, hi = files[name]
        if writer not in WRITERS or action not in ACTIONS:
            raise ValueError("Invalid author or action")
        if not lo <= start <= end <= hi or (action == "INSERT" and start != end):
            raise ValueError("Target outside supplied context")
        marks = {(name, i) for i in range(start, end+1)}
        if marks & used:
            raise ValueError("Overlapping targets")
        used.update(marks)
        targets[key] = dict(file=name, start=start, end=end, writer=writer, action=action,
                            original="\n".join(lines[start-1:end]))
    paper = dict(goal=spec["goal"], decisions=spec.get("decisions", []),
                 manuscript=context, targets=targets)
    moves = spec.get("moves", {})
    if set(moves) != {k for k,v in targets.items() if v["action"] == "MOVE"}:
        raise ValueError("Specify a destination for every MOVE")
    if moves:
        for destination in moves.values():
            if targets.get(destination, {}).get("action") != "KEEP":
                raise ValueError("Use a fixed anchor for moves")
        paper["moves"] = moves
    return paper


def bind(run, name, value):
    path = run.root / (name + ".json")
    if path.exists():
        if load(path) != value:
            raise ValueError("Changed revision record: " + name)
    elif run.authorized:
        save(path, value)
    else:
        raise ValueError("Missing revision record: " + name)


def read(run, paper):
    bind(run, "edition", paper)
    intent = run.call("intent", "author_steward", encode(dict(
        task="Read the existing manuscript. Give a compact author memo in English, at most 320 "
             "words. Name the central insight, the authors' voice, two specific passages to keep, "
             "important technical distinctions and what each section contributes. Preserve author "
             "decisions. No peer review. This memo will guide coauthors.",
        **paper)))
    return intent


def explore(run, paper, intent):
    def idea(role):
        return run.call("idea-" + role, role, encode(dict(
            task="Help revise this manuscript from your own perspective. Give a distinct concrete "
                 "writing opportunity, demonstrate it with 2-4 polished sentences for a named target "
                 "and say what to retain. Under 170 words total. No refereeing or new experiments.",
            steward=intent, **paper)))
    return parallel(("creative_director", *WRITERS), idea)


def proposals(text, expected):
    """Accept raw LaTeX without JSON backslash escaping."""
    marks = list(re.finditer(r"(?m)^@@([a-zA-Z][a-zA-Z0-9_-]*)[ \t]*$", text))
    if (not marks or text[:marks[0].start()].strip() or len(marks) != len(expected)
            or {m[1] for m in marks} != set(expected)):
        raise ValueError("Check draft headings against assignments")
    result = {}
    for j, mark in enumerate(marks):
        end = marks[j+1].start() if j+1 < len(marks) else len(text)
        body = text[mark.end():end].strip()
        if not body or "```" in body:
            raise ValueError("Expected plain manuscript prose")
        result[mark[1]] = body
    return result


def boundaries(paper, spec, span=4):
    """Neighbors from the authorized reading range only, in original coordinates."""
    result = {}
    for key, target in paper["targets"].items():
        name = target["file"]
        offset = (spec["read"][name] or [1])[0]
        lines = paper["manuscript"][name].splitlines()
        lo, hi = target["start"]-offset, target["end"]-offset+1
        result[key] = dict(before="\n".join(lines[max(0,lo-span):lo]),
                           after="\n".join(lines[hi:hi+span]))
    return result


def draft_sections(run, paper, plan, intent="", art=""):
    targets = paper["targets"]
    groups = defaultdict(dict)
    for key, row in targets.items():
        if row["action"] not in ("KEEP", "MOVE"):
            groups[row["writer"]][key] = row

    def draft(role):
        task = (
            "Revise only your assigned passages in the original language as one confident coauthor. "
            "Use our plan, keep distinctive strong lines. REFINE preserves substantive detail. "
            "REWRITE selects the best evidence. MERGE combines the supplied range. INSERT writes "
            "only new text immediately before the given anchor. Preserve every citation, reference, "
            "equation and necessary notation verbatim, original commands and braces including "
            "caption wrappers. Maintain continuity at each boundary, including equations that follow. "
            "Never invent data, sources or new limitations. Keep measurements attached to conditions. "
            "No semicolons or parenthetical asides in prose. Do not expand the length needlessly. "
            "For EACH assigned ID return a line @@ID followed by raw replacement text. Use single "
            "LaTeX backslashes in TeX. No fences, headings beyond @@ID, markup commentary or notes.")
        packet = dict(task=task, assigned=groups[role], plan=plan, steward=intent,
                      goal=paper["goal"], decisions=paper["decisions"], visualist=art,
                      manuscript=paper["manuscript"])
        raw = run.call("write-"+role, role, encode(packet))
        return proposals(raw, groups[role])

    drafts = {k:v for group in parallel(list(groups), draft).values() for k,v in group.items()}
    bind(run, "drafts", drafts)
    return drafts


def continue_revision(run, paper, intent, ideas, args):
    art = args.visual_note.read_text(encoding="utf8") if args.visual_note else ""
    targets = paper["targets"]
    task = ("Lead a revision. Pick a coherent through-line. Honor the author's actions and "
            "protected passages. Decide concretely how each requested edit should work or suggest "
            "KEEP if already strong. No study evaluation. Give one instruction per target, naming "
            "each ID. Handle transitions, technical scope and voice. At most 350 words in English.")
    plan = run.call("plan", "corresponding_author", encode(dict(
        task=task, steward=intent, alternatives=ideas, visualist=art, **paper)))
    bind(run, "plan", dict(intent=intent, ideas=ideas, plan=plan, visualist=art))
    if args.until == "plan":
        return
    drafts = draft_sections(run,paper,plan,intent,art)
    if args.until == "write":
        return
    from revision_patch import resolve_edits
    text = resolve_edits(paper, drafts, load(args.edits) if args.edits else {})

    def inspect(role):
        packet = dict(original=targets, revised=text, moves=paper.get("moves", {}))
        if role == "corresponding_author":
            packet.update(plan=plan, original_neighbors=boundaries(paper, load(args.spec)))
        else:
            packet["manuscript"] = paper["manuscript"]
        task = ("Read the revised passages together as a corresponding author. Locate only concrete "
                "transitions, redundancies or conflicting terminology across boundaries. Offer exact "
                "replacement wording or state none. No scientific verdict." if role == "corresponding_author"
                else "Copy check only AI-introduced factual discrepancies against the originals and "
                     "manuscript. Bind each changed measurement to method, population and condition. "
                     "Check citations, formula meaning and planned vs completed. Omitting secondary "
                     "results is fine. Identify only concrete discrepancies with target ID, original "
                     "evidence and minimal local repair. No referee comments or demands for evidence.")
        return run.call("finish-"+role, role, encode(dict(task=task+" Under 220 words.", **packet)))
    notes = parallel(["corresponding_author", "source_scholar"], inspect)
    bind(run, "handoff", dict(revised=text, notes=notes))


def preview(paper, args):
    """Inventory caller-supplied inputs and recipients before any model calls."""
    from author_calls import SKILL
    roles = load(SKILL/"assets/roles.json")["roles"]
    writers = sorted({v["writer"] for v in paper["targets"].values()
                      if v["action"] not in ("KEEP", "MOVE")})
    stages = [
        ("read", ["author_steward"], ["paper"]),
        ("ideas", ["creative_director", *WRITERS], ["paper", "steward memo"]),
        ("plan", ["corresponding_author"], ["paper", "memo", "ideas", "visual_note"]),
        ("write", writers, ["goal", "decisions", "manuscript", "assigned targets",
                            "memo", "plan", "visual_note"]),
        ("finish", ["corresponding_author"],
         ["targets", "plan", "original neighbors", "revised passages including edits"]),
        ("finish", ["source_scholar"],
         ["manuscript", "targets", "revised passages including edits"]),
    ]
    result = {"dispatch":False, "paper":paper, "recipients":[]}
    for stage, names, inputs in stages:
        for name in names:
            route = roles[name]
            result["recipients"].append(dict(stage=stage, role=name, inputs=inputs,
                                             model=route["model"], effort=route["effort"]))
        if stage == "plan":
            result["visual_note"] = args.visual_note.read_text(encoding="utf8") if args.visual_note else ""
        if stage == "finish":
            result["edits"] = load(args.edits) if args.edits else {}
        if stage == args.until and stage != "finish":
            break
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("spec", type=Path)
    parser.add_argument("edition", type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--authorized", action="store_true")
    mode.add_argument("--replay", action="store_true")
    parser.add_argument("--until", choices=["read", "ideas", "plan", "write", "finish"], default="finish")
    parser.add_argument("--visual-note", type=Path)
    parser.add_argument("--edits", type=Path)
    args = parser.parse_args()
    paper = freeze(args.root, load(args.spec))
    if not args.authorized and not args.replay:
        print(encode(preview(paper, args)))
        return
    if args.edition.resolve().is_relative_to(args.root.resolve()):
        parser.error("Keep the edition outside the manuscript")
    run = Sessions(args.edition, authorized=args.authorized)
    if args.authorized:
        run.root.mkdir(mode=0o700, parents=True, exist_ok=True)
    intent = read(run, paper)
    if args.until == "read":
        return
    ideas = explore(run, paper, intent)
    if args.until == "ideas":
        return
    continue_revision(run, paper, intent, ideas, args)


if __name__ == "__main__":
    main()
