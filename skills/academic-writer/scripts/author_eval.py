"""Blind comparison shared by the studio and the fixed-topic model trial."""
from authorship import READERS, blind, parallel, unpack
from author_calls import encode


def ballot(run, name, role, texts, evidence):
    identities, entries = blind(run, name + "-" + role, texts)
    if role == "author_scientist":
        task = ("Check each anonymous abstract against the source. Identify major errors such as "
                "false facts, wrong denominator, unsupported promises, misleading omissions or "
                "scope changes. Mere compression, qualitative argument and absence of secondary "
                "details are acceptable. JSON only: object keyed by exact IDs. Each value must "
                "have major (boolean) and reason (string, cite evidence location).")
        packet = dict(task=task, candidates=entries, evidence=evidence)
    else:
        task = ("Rank every anonymous abstract for which would most make you read the paper. "
                "Weigh scientific insight, appeal, persuasion, selectivity, coherence, natural "
                "voice and avoidance of defensive prose. JSON only: order (array of all exact "
                "IDs from best to worst, no ties), reason (brief explanation), reject_all (boolean).")
        packet = dict(task=task, candidates=entries)
    value = unpack(run.call(name + "-" + role, role, encode(packet)))
    if role == "author_scientist":
        if set(value) != set(identities) or not all(
                type(v["major"]) is bool and isinstance(v["reason"], str) and v["reason"].strip()
                for v in value.values()):
            raise ValueError("Incomplete science review")
        return {identities[a]: item for a, item in value.items()}
    order = value["order"]
    if (not isinstance(order, list) or sorted(order) != sorted(identities)
            or type(value["reject_all"]) is not bool or not isinstance(value["reason"], str)
            or not value["reason"].strip()):
        raise ValueError("Incomplete ranking")
    return dict(value, order=[identities[a] for a in order])


def evaluate(run, name, texts, evidence):
    if len(texts) < 2:
        raise ValueError("Need independent candidates")
    votes = parallel((*READERS, "author_scientist"),
                     lambda role: ballot(run, name, role, texts, evidence), workers=4)
    return dict(votes=votes, results=tabulate(texts, votes))


def tabulate(texts, votes):
    results = {}
    for key, text in texts.items():
        words = len(text.split())
        ranks = [votes[r]["order"].index(key) + 1 for r in READERS]
        major = votes["author_scientist"][key]["major"]
        results[key] = dict(words=words, major=major, ranks=ranks,
                            eligible=not major and 0 < words <= 200 and "\n\n" not in text
                            and not text.startswith(("#", "**", "Abstract:")))
    return results
