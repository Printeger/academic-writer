#!/usr/bin/env python3
"""Schedule a manuscript, prepare isolated briefs and record real calls. No automatic sends."""
import argparse
import hashlib
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
import routing
import workflow_state as ws
from paper import DIR, clean, content, digest, local, read_json, require


def graph(state):
    """Ordered groups can be delegated in parallel within their prerequisites."""
    tasks = {}

    def add(key, parents=(), role=None, instruction="", *, mode="main", inputs=(), share=()):
        tasks[key] = dict(parents=list(parents), role=role, mode=mode, instruction=instruction,
                          inputs=list(inputs), share=list(share))
        return key

    initial = [add("idea." + role, (), role, goal, inputs=["reading", "evidence"]) for role, goal in {
        "scholar": "Separate located craft examples, their actual access and the closest novelty challenger.",
        "architect": "Compare two or three genuinely different stories where supported.",
        "visualist": "What should the reader see first? Identify a reference and a distinct spatial alternative.",
        "scientist": "Identify the strongest established insight and what would distinguish competing mechanisms.",
        "skeptic": "Which plausible rival could change the main claim? Give the smallest decisive comparison."
    }.items()]
    add("idea.editor", initial, "editor", "Select a question, remembered finding and supporting evidence. Explain the tradeoff.",
        inputs=["reading", "evidence"], share=initial)
    designs = [add("design." + role, ["idea.editor"], role, goal,
                   inputs=["reading", "evidence"], share=["idea.editor"]) for role, goal in {
        "architect": "Build a paragraph blueprint and mathematical through-line. Match claims to experiments.",
        "scientist": "Map claims to distinguishing controls, proof obligations, outcomes, units and missing evidence.",
        "visualist": "Storyboard the figure sequence, callouts and sources. Give alternative layouts for key concepts."
    }.items()]
    add("design.editor", designs, "editor", "Reconcile the position, paragraph plan, storyboard, analysis and style. Stop before prose.",
        inputs=["reading"], share=["idea.editor", *designs])
    add("decision", ["design.editor"], inputs=["plan"])
    closed = []
    for key, chapter in state["chapters"].items():
        prefix = "chapter." + key + "."
        ctx = ["plan", "context:" + key]
        before = []
        for role, question in {
            "scholar": "Select relevant section examples, locators and transferable craft from inspected work. Name gaps.",
            "architect": "Shape the section around one idea, the necessary mathematics and the next reader question.",
            "scientist": "Check the definition, derivation or comparison against the working evidence.",
            "visualist": "Plan this chapter's figure placement and distinct conceptual viewpoints."
        }.items():
            if role == "scholar" and chapter["reuse"]:
                continue
            if role in ("scientist", "visualist") and not chapter[role]:
                continue
            before.append(add(prefix + role, ["decision"], role, question,
                              inputs=ctx + (["reading"] if role == "scholar" else ["evidence"])))
        write = add(prefix + "write", before, "editor", "Write only this section in the author's voice. Let the concrete relation carry the idea.",
                    inputs=ctx + ["voice", "evidence", "style"], share=before)
        snap = add(prefix + "draft", [write])
        reverse = add(prefix + "reverse", [snap], "architect",
                      "Blind reverse outline. Derive each paragraph's actual job and the hardest transition only from this text.",
                      inputs=[snap])
        checks = [add(prefix + "compare", [reverse], "architect",
                      "Compare the reverse outline with the blueprint. Identify costly drift or a better discovery.",
                      inputs=[snap, "plan"], share=[reverse])]
        for role in ("scientist", "visualist"):
            if chapter[role]:
                checks.append(add(prefix + "check-" + role, [snap], role,
                                  "Review this section against the provided materials. Locate only consequential changes.",
                                  inputs=[snap, "context:" + key, "evidence"]))
        closed.append(add(prefix + "revise", checks, "editor",
                          "Resolve material findings. Return the revised section and what to recheck separately. Preserve effective lines.",
                          inputs=[snap, "voice", "style"], share=checks))
    add("review", closed or ["decision"])
    reviews = [add("review." + role, ["review"], role, question, inputs=["review", *extras])
               for role, question, extras in (
                   ("architect", "Trace the remembered claim from opening to conclusion. Compare the actual logic and space with the plan.", ["plan"]),
                   ("scientist", "Audit both overclaim and underclaim, including the key derivation and data.", ["evidence", "all-context"]),
                   ("skeptic", "Challenge novelty and interpretation fairly. Classify only surviving issues.", ["evidence", "all-context"]),
                   ("visualist", "Read figure sequence, placement, captions and actual supplied pages at print scale. Declare unseen material.", ["style"]))]
    add("review.editor", reviews, "editor",
        "Adjudicate substantive issues against the evidence. Return a clean, scientifically stable manuscript for a fresh reader.",
        inputs=["review", "evidence", "voice", "all-context"], share=reviews)
    add("literary", ["review.editor"])
    add("critic", ["literary"], "editor",
        "Independent first reading. Report the remembered finding, first stumble, lines to keep and precise repairs.",
        mode="copyedit", inputs=["literary", "voice"])
    add("author", ["critic"], "editor",
        "As Final Author decide each language change. Keep the warranted strength, technical meaning and authorial cadence. Return clean final text.",
        inputs=["literary", "voice", "style"], share=["critic"])
    add("proof", ["author"])
    add("proof.scientist", ["proof"], "scientist",
        "Verify the delivered wording against the evidence and the stable copy. Recheck changed claims, notation, numbers and contrary outcomes.",
        inputs=["proof", "literary", "evidence", "all-context"])
    if state["pdf"] or state["records"].get("proof", {}).get("images"):
        add("proof.visualist", ["proof"], "visualist",
            "Inspect the actual delivered pages for meaning, caption agreement and visual legibility at print size.",
            inputs=["proof"])
    for key in state.get("deep", {}):
        if key in tasks:
            tasks[key]["mode"] = "deep"
    return tasks


def material(root, state, name):
    if name == "reading":
        return ws.documents(root, "scope", "reading")
    if name == "style":
        return {f: v for f, v in ws.documents(root, "reading").items() if f.endswith(".md")}
    if name == "plan":
        return ws.documents(root, "plan")
    if name == "voice":
        return ws.read_text(root, state["voice"]) if state["voice"] else ""
    if name == "evidence":
        return {p: ws.read_text(root, p) for p in state["evidence"]}
    if name.startswith("context:"):
        ch = state["chapters"][name.split(":", 1)[1]]
        return {"purpose": ch["purpose"], "reused reading": ch["reuse"],
                "sources": {p: ws.read_text(root, p) for p in ch["context"]}}
    if name == "all-context":
        return {k: material(root, state, "context:" + k)["sources"] for k in state["chapters"]}
    return state["records"][name]["snapshot"]["reading"]


def build(root, state, key, task):
    inputs = {name: material(root, state, name) for name in task["inputs"]}
    parents = {p: state["records"][p]["id"] for p in task["parents"]}
    info = {"task": key, "parents": parents, "input": ws.fingerprint(inputs)}
    if key == "decision" or not task["parents"]:
        records = read_json(root, "STATE")["records"]
        info["notebook"] = {k: records[k]["files"] for k in
                            (["plan"] if key == "decision" else ["scope", "reading"])}
    if not task["role"]:
        if key == "review":
            require(state["chapters"], "Register the chapters first")
        return info, None
    role = task["role"]
    images = {}
    for name in task["inputs"]:
        src = state["records"].get(name, {})
        if role == "visualist" or (role == "scientist" and key.endswith("check-scientist")):
            for f, old in src.get("images", {}).items():
                require(digest(local(root, f)) == old, "Refresh changed page at " + name)
                images[f] = old
    # A blind reader gets neither upstream outputs nor their identifying names.
    blind = key == "critic" or key.endswith(".reverse")
    body = {"task": task["instruction"], "material": inputs}
    if blind:
        body["material"] = {"text": next(iter(inputs.values()))}
        if inputs.get("voice"):
            body["material"]["voice"] = inputs["voice"]
    else:
        body["assignment"] = key
        body["advisory"] = {p: state["records"][p]["output"] for p in task["share"]}
    if images:
        body["attached_pages"] = images
    brief = content(body)
    mode = task["mode"]
    provider = routing.request(role, mode, None, brief)["provider"]
    req = routing.request(role, mode, state["models"][provider], brief)
    info["request"] = ws.fingerprint(req)
    return info, dict(request=req, images=list(images), image_sha256=list(images.values()), brief_sha256=hashlib.sha256(brief.encode()).hexdigest())


def verify_record(root, state, key, record, info, job):
    require(info == record["binding"], "Inputs or upstream decisions changed")
    require(record["id"] == ws.fingerprint({k: v for k, v in record.items() if k != "id"}),
            "Stored record changed")
    if job:
        req = job["request"]
        rc = record["receipt"]
        errors = routing.validate(rc, req["role"], req["pass"], req["model"], req["brief"], record["output"])
        require(not errors, ", ".join(errors))
        require(state["sessions"].get(rc["session_id"]) == record["id"], "Session missing or reused")
    else:
        require(clean(record["note"]), "Missing checkpoint note")
        if key == "decision":
            require(record["decision"] in {"approved", "write-through"}, "No design decision")
        else:
            require(record["snapshot"]["text"], "Missing manuscript snapshot")
            for f, old in record.get("images", {}).items():
                require(digest(local(root, f)) == old, "Page image changed: " + f)
            if key == "proof":
                for f, old in record["files"].items():
                    require(digest(local(root, f)) == old, "Delivered file changed: " + f)
                require(record["snapshot"] == ws.snapshot(root, state["entry"]), "Delivery source set changed")


def inspect(root, state):
    _, book = ws.notebook(root)
    graph_status = {}
    for key, task in graph(state).items():
        deps = [p for p in task["parents"] if graph_status[p]["status"] != "recorded"]
        stage = "reading" if not task["parents"] else "plan" if key == "decision" else None
        if stage and book[stage]["status"] not in ("recorded", "partial"):
            deps.append("paper:" + stage)
        if key == "review" and not state["chapters"]:
            deps.append("register chapters")
        if deps:
            graph_status[key] = dict(status="waiting", needs=deps)
            continue
        try:
            info, job = build(root, state, key, task)
            rec = state["records"].get(key)
            if rec:
                verify_record(root, state, key, rec, info, job)
            graph_status[key] = {"status": "recorded" if rec else "ready"}
        except (ValueError, KeyError, OSError, TypeError) as exc:
            graph_status[key] = dict(status="stale", reason=str(exc))
    return graph_status


def prepare(root, state, key):
    tasks = graph(state)
    require(key in tasks, "Unknown task. See status.")
    row = inspect(root, state)[key]
    require(row["status"] in ("ready", "stale"), "Task unavailable: " + str(row))
    return build(root, state, key, tasks[key])


def store(state, key, info, **fields):
    old = state["records"].get(key)
    rec = dict(binding=info, date=ws.now(), **fields)
    rec["id"] = ws.fingerprint(rec)
    if "receipt" in fields:
        sid = fields["receipt"]["session_id"]
        require(sid not in state["sessions"], "Session already recorded. Use a fresh context.")
        state["sessions"][sid] = rec["id"]
    if old:
        state["history"].append({"task": key, "id": old["id"], "date": old["date"]})
    state["records"][key] = rec


def record_run(root, state, key, receipt, output):
    info, job = prepare(root, state, key)
    require(job, "Expected a role task")
    require(isinstance(receipt, dict), "Expected a receipt")
    req = job["request"]
    errors = routing.validate(receipt, req["role"], req["pass"], req["model"], req["brief"], output)
    require(not errors, ", ".join(errors))
    require(not job["images"] or receipt["backend"] != "adapter", "Text adapter cannot inspect pages")
    if job["images"]:
        require(receipt.get("image_sha256") == [digest(local(root, p)) for p in job["images"]],
                "Receipt must account for attached page images in order")
    store(state, key, info, receipt=receipt, output=output)


def capture(root, state, key, note, *, source=None, images=(), decision=None):
    info, job = prepare(root, state, key)
    require(not job and clean(note), "Checkpoint needs a concrete decision or verification note")
    if key == "decision":
        require(decision in ("approved", "write-through"), "Record author approval or explicit write-through")
        require(not images and not source, "Record the plan with paper.py before the decision")
        store(state, key, info, note=note, decision=decision)
        return
    require(not decision, "Only the design decision takes --decision")
    section = key.startswith("chapter.")
    require(section == bool(source), "Use --source only for a standalone clean chapter")
    require(not source or not source.startswith(DIR + "/"), "Do not send the notebook as prose")
    require(key != "literary" or not images, "Critic takes clean text only")
    snap = ws.snapshot(root, source or state["entry"])
    if key in ("review", "proof") and any("\\includegraphics" in text or "![" in text for text in snap["text"].values()):
        require(images, "Review the illustrated manuscript with the actual page images")
    if key == "literary":
        require(not ws.issue_checks(root, state), "Resolve open or changed issues before the literary read")
    image_map = {}
    for f in images:
        path = local(root, f)
        require(path.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp") and path.stat().st_size,
                "Provide actual page images")
        with path.open("rb") as stream:
            head = stream.read(12)
        require(head.startswith((b"\x89PNG\r\n\x1a\n", b"\xff\xd8\xff")) or
                (head.startswith(b"RIFF") and head[8:12] == b"WEBP"), "Invalid page image signature")
        image_map[f] = digest(path)
    files = {}
    if section and state["chapters"][key.split(".")[1]]["visualist"]:
        require(image_map, "Visual chapter needs the actual placed preview")
    if key == "review" and (state["pdf"] or read_json(root, "figures") or
                            any(ch["visualist"] for ch in state["chapters"].values())):
        require(image_map, "Visual review needs actual working page images")
    if key == "proof":
        import figure_review
        assets = figure_review.check(DIR + "/figures.json", root)
        for name in assets["files"]:
            files[Path(name).relative_to(root).as_posix()] = digest(Path(name))
        if state["pdf"]:
            pdf = local(root, state["pdf"])
            with pdf.open("rb") as stream:
                require(stream.read(5) == b"%PDF-", "Expected an actual PDF")
            files[state["pdf"]] = digest(pdf)
        if state["pdf"] or assets["figures"] or state["records"]["review"].get("images"):
            require(image_map, "Attach print-size page renders for the delivered edition")
    store(state, key, info, note=note, snapshot=snap, images=image_map, files=files)


def reopen(state, key, why):
    """A targeted restart for changed material, never an empty audit loop."""
    rec = state["records"].get(key)
    require(rec and clean(why), "Specify the prior task and a new material goal")
    require(not any(h["task"] == key and h.get("reason") == why for h in state["history"]),
            "Repeated restart without a new goal")
    state["history"].append({"task": key, "id": rec["id"], "date": ws.now(), "reason": why})
    del state["records"][key]


def cli():
    ap = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    ap.add_argument("--root", required=True, type=Path)
    sub = ap.add_subparsers(dest="command", required=True)
    p = sub.add_parser("start")
    for field in ("entry", "gemini", "codex"):
        p.add_argument("--" + field, required=True)
    p.add_argument("--voice")
    p.add_argument("--pdf")
    p.add_argument("--evidence", action="append", default=[])
    p = sub.add_parser("chapter")
    p.add_argument("key")
    p.add_argument("--purpose", required=True)
    p.add_argument("--context", action="append", default=[])
    p.add_argument("--technical", action="store_true")
    p.add_argument("--visual", action="store_true")
    p.add_argument("--reuse", help="Exact still-current section exemplars and decision")
    sub.add_parser("status")
    for cmd in ("brief", "run", "import", "capture", "reopen", "result"):
        p = sub.add_parser(cmd, allow_abbrev=False)
        p.add_argument("key")
        if cmd in ("run", "brief"):
            p.add_argument("--deep", action="store_true")
        if cmd == "run":
            p.add_argument("--authorized", action="store_true")
            p.add_argument("--backend", choices=["codex-cli", "adapter"], required=True)
            p.add_argument("--adapter")
            p.add_argument("--timeout", type=int, default=900)
        if cmd == "import":
            p.add_argument("--receipt", required=True)
            p.add_argument("--output", required=True)
        if cmd in ("capture", "reopen"):
            p.add_argument("--note", required=True)
        if cmd == "capture":
            p.add_argument("--decision", choices=["approved", "write-through"])
            p.add_argument("--source")
            p.add_argument("--image", action="append", default=[])
    p = sub.add_parser("issue")
    p.add_argument("key")
    p.add_argument("action", choices=["open", "fixed", "scoped", "rejected", "reverified"])
    p.add_argument("--kind", choices=["error", "gap", "alternative", "preference"])
    p.add_argument("--track", action="append", default=[])
    p.add_argument("--note", required=True)
    args = ap.parse_args()
    root = args.root.resolve(strict=True)
    cmd, key = args.command, getattr(args, "key", None)
    if cmd == "start":
        state = ws.start(root, args.entry, args.gemini, args.codex, args.evidence, args.voice, args.pdf)
    else:
        state = ws.open_studio(root)
    if cmd == "status":
        table = inspect(root, state)
        return dict(tasks=table, ready=[k for k, v in table.items() if v["status"] in ("ready", "stale")],
                    decision=(state["records"]["decision"]["decision"] if table["decision"]["status"] == "recorded" else None),
                    issues=ws.issue_checks(root, state))
    if cmd == "chapter":
        ws.identifier(key)
        require(clean(args.purpose) and (args.reuse is None or clean(args.reuse)), "Specify chapter decisions")
        for name in args.context:
            require(not name.startswith(DIR + "/"), "Keep author logs separate from evidence")
            ws.read_text(root, name)
        require(key not in state["chapters"], "Chapter already registered")
        state["chapters"][key] = dict(purpose=args.purpose, context=args.context, reuse=args.reuse,
                                      scientist=args.technical, visualist=args.visual)
    if cmd == "issue":
        ws.change_issue(root, state, key, args.action, args.note, args.track, args.kind)
    if cmd == "reopen":
        reopen(state, key, args.note)
    if cmd == "result":
        return {"status": inspect(root, state)[key], "record": state["records"][key]}
    if cmd == "capture":
        capture(root, state, key, args.note, source=args.source, images=args.image, decision=args.decision)
    if cmd in ("brief", "run", "import"):
        if (getattr(args, "deep", False) or
                (cmd == "import" and json.loads(ws.read_text(root, args.receipt)).get("pass") == "deep")):
            require(graph(state)[key]["role"] in ("scientist", "skeptic"), "Deep mode unavailable")
            state.setdefault("deep", {})[key] = True
        _, job = prepare(root, state, key)
        require(job, "Use capture for this checkpoint")
        if cmd == "brief":
            return job
        request = job["request"]
        if cmd == "run":
            receipt, output = routing.execute(
                request["role"], request["pass"], request["model"], request["brief"], root, args.backend,
                adapter=args.adapter, images=[local(root, f) for f in job["images"]],
                timeout=args.timeout, authorized=args.authorized)
        else:
            receipt = json.loads(ws.read_text(root, args.receipt))
            require(receipt.get("backend") == "native", "Import only native host attestations")
            output = local(root, args.output).read_bytes().decode("utf-8")
        record_run(root, state, key, receipt, output)
    ws.commit(root, state)
    return {"recorded": key or "start", "revision": state["revision"]}


if __name__ == "__main__":
    try:
        print(content(cli()), end="")
    except (OSError, ValueError, KeyError, AttributeError, TypeError) as exc:
        sys.exit("coordinator: " + str(exc))
