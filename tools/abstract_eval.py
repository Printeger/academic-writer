"""Blind first readings and block preferences, independent of the writing sessions."""
import argparse
import json
import random
import secrets
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from pilot_calls import Pilot, digest, encode, load, save
import routing

READERS = ("human", "gemini", "codex")
RECALL = ("idea", "evidence", "boundary", "cut")


def assignment(seed):
    rng = random.Random(seed)
    arms = list("ABC")
    blocks = list("123")
    rng.shuffle(arms)
    rng.shuffle(blocks)
    return [{rng.randbytes(5).hex(): n + arm for arm in arms[i:] + arms[:i]}
            for i, n in enumerate(blocks)]


def layout(root, reader):
    path = root / "private" / (reader + ".json")
    if not path.exists():
        save(path, secrets.randbits(128))
    return assignment(load(path))


def final_text(root, key):
    record = load(root / "calls" / (key + "-final.json"))
    req, out, rc = record["request"], record["output"], record["receipt"]
    if (digest(encode(req)) != record["fingerprint"] or
            req["role"] != ("abstract_writer" if key[-1] == "C" else "editor") or
            routing.validate(rc, req["role"], req["pass"], req["model"], req["brief"], out)
            or load(root / "sessions" / (digest(rc["session_id"]) + ".json")) != key + "-final"):
        raise ValueError("Invalid final record " + key)
    return out.strip()


def public_block(root, group):
    return [{"id": alias, "text": final_text(root, key)} for alias, key in group.items()]


def packet(root):
    groups = [public_block(root, group) for group in layout(root, "human")]
    return {"packet": digest(encode(groups)), "groups": groups}


def emit(root):
    data = json.dumps(packet(root), ensure_ascii=False).replace("<", "\\u003c")
    template = Path(__file__).with_name("blind_review.html").read_text()
    path = root / "blind-review.html"
    html = template.replace("/*PACKET*/", data)
    if path.exists() and path.read_text() != html:
        raise ValueError("Existing blind packet differs")
    if not path.exists():
        with path.open("x") as handle:
            handle.write(html)
    return path


def parsed(text):
    text = text.strip()
    fence = chr(96) * 3
    if text.startswith(fence) and text.endswith(fence):
        text = text[len(fence):-len(fence)].strip().removeprefix("json").strip()
    return json.loads(text)


def check_recall(answer):
    if not isinstance(answer, dict) or set(answer) != set(RECALL) or not all(
            isinstance(v, str) and v.strip() for v in answer.values()):
        raise ValueError("Incomplete first reading")


def check_rank(answer, group):
    if (not isinstance(answer, dict) or set(answer) != {"ranks", "reject_all", "reason"}
            or not isinstance(answer["reason"], str) or not answer["reason"].strip()
            or type(answer["reject_all"]) is not bool or not isinstance(answer["ranks"], dict)
            or set(answer["ranks"]) != set(group)
            or not all(type(v) is int and 1 <= v <= 3 for v in answer["ranks"].values())
            or min(answer["ranks"].values()) != 1):
        raise ValueError("Malformed ranking")


def recall(p, reader, alias, text):
    prompt = ("Read the anonymous abstract once. No tools. Return only a JSON object with "
              "four short nonempty English strings: idea (what changed), evidence (why), "
              "boundary (what remains unsupported), cut (which sentence to remove and why, "
              "or why none). State if unclear. No markup.\n\n" + text)
    raw = p.call("read-" + reader + "-" + alias, "reader_" + reader, prompt)
    result = parsed(raw)
    check_recall(result)
    return result


def rank(p, reader, group):
    for alias in group:
        check_recall(parsed(load(p.root / "calls" / ("read-" + reader + "-" + alias + ".json"))["output"]))
    prompt = ("Compare these anonymous abstracts as an interdisciplinary colleague. Prioritize scientific "
              "insight, persuasive evidence, natural prose, selection, coherence and readability. "
              "Return JSON only with ranks (map each exact id to integer 1 best to 3 worst, ties allowed, "
              "at least one 1), reject_all (boolean), reason (one short explanation). No tools.\n"
              + encode(public_block(p.root, group)))
    result = parsed(p.call("rank-" + reader + "-" + next(iter(group)), "reader_" + reader, prompt))
    check_rank(result, group)
    return result


def review(p, reader):
    groups = layout(p.root, reader)
    with ThreadPoolExecutor(3) as pool:
        tasks = [pool.submit(recall, p, reader, alias, final_text(p.root, key))
                 for group in groups for alias, key in group.items()]
        for task in tasks:
            task.result()
        list(pool.map(lambda group: rank(p, reader, group), groups))


def human_import(root, path):
    data = load(path)
    if data["packet"] != packet(root)["packet"]:
        raise ValueError("Wrong packet")
    groups = layout(root, "human")
    if set(data["reads"]) != set().union(*groups) or len(data["votes"]) != len(groups):
        raise ValueError("Missing reviews")
    for v in data["reads"].values():
        check_recall(v)
    for group, vote in zip(groups, data["votes"]):
        check_rank(vote, group)
    save(root / "private/human-response.json", data)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("action", choices=["html", "import", "gemini", "codex"])
    parser.add_argument("--response", type=Path)
    parser.add_argument("--authorized", action="store_true")
    args = parser.parse_args()
    if args.action == "html":
        print(emit(args.root))
    elif args.action == "import":
        human_import(args.root, args.response)
    else:
        review(Pilot(args.root, authorized=args.authorized), args.action)
