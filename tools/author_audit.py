"""Offline verification of the v0.7.1 IAP trial including the two separate diagnostics."""
import argparse
from collections import Counter
from pathlib import Path
from pilot_calls import Pilot, Sessions, digest, load
from author_trial import trial
from author_compare import compare
from author_probe import probe
from author_reference import verify
from iap_authors import ROUTES


def category(key):
    if key.startswith(("screen_", "initial-", "repeat_", "confirm-")):
        return "models"
    return key.split("-")[0]


def verify_receipts(run):
    ids = set()
    counts, usage = Counter(), {}
    for path in sorted((run.root / "calls").glob("*.json")):
        key = path.stem
        item = load(path)
        req, receipt = item["request"], item["receipt"]
        run.call(key, req["role"], req["brief"], req["pass"])
        if receipt["session_id"] in ids:
            raise ValueError("Reused session")
        ids.add(receipt["session_id"])
        if receipt["provider"] == "codex":
            archive = run.root / ".academic-writer" / "dispatch" / Path(receipt["record"]).name
            if (archive / "result.md").read_text().strip() != item["output"].strip():
                raise ValueError("Mismatched archived response")
            if req["model"] not in receipt["argv"]:
                raise ValueError("Missing requested CLI model")
        group = category(key)
        counts[group] += 1
        info = usage.setdefault((group, receipt["provider"]), Counter())
        info.update(calls=1, seconds=round(item["seconds"], 1),
                    reported_model=int(bool(receipt["reported_model"])),
                    reported_effort=int(bool(receipt["reported_effort"])))
        if receipt.get("usage"):
            info.update({k: v for k, v in receipt["usage"].items() if isinstance(v, int)})
            info.update(usage_records=1)
    if len(ids) != len(list((run.root / "sessions").glob("*.json"))):
        raise ValueError("Unbound session")
    print("accepted", len(ids), counts)
    for (group, provider), totals in sorted(usage.items()):
        print(group, provider, dict(totals))
    for failure in sorted((run.root / "failures").glob("*.json")):
        record = load(failure)
        key = failure.stem.rsplit("-", 1)[0]
        retry = run.root / "calls" / (key + ".json")
        same = retry.exists() and load(retry)["fingerprint"] == record["fingerprint"]
        print("failure", key, round(record["seconds"], 1), record["error"], "same request recovered", same)
    return counts


def manuscripts(run):
    """Unblinded readings for the author. Do not give these to blind participants."""
    paragraphs = ["# IAP · 摘要原稿与修订对照", "请在完成匿名初读后打开。保留模型原文，包含未通过核查的样本。"]
    for group, title in (("fixed", "同题新作者"), ("control", "旧 Editor · 三稿被拒，以下为补充样本"), ("open", "自由选题")):
        result = load(run.root / "private" / (group + "-result.json"))
        paragraphs.extend(["## " + title + " · " + result["status"],
                           "### 修订稿", result["abstract"], "### 入选初稿", result["original"],
                           "### 选材说明", result["memo"], "### 主编判断", result["alignment"]["reason"]])
        for issue in result["science"]:
            paragraphs.extend(["> " + issue["span"], issue["meaning"], issue["source"]])
        paragraphs.append("### 其他初稿")
        for i in range(3):
            item = load(run.root / "calls" / (group + "-draft-" + str(i) + ".json"))
            if item["output"].strip() != result["original"]:
                paragraphs.extend(["#### " + item["request"]["role"] + " · " + str(i+1),
                                   item["output"].strip()])
    paragraphs.extend(["## 补充探索 · 只看自己选出的证据",
                       load(run.root / "calls" / "probe-retold.json")["output"].strip(),
                       "## 单独编写的编辑示例 · 不计入模型试验",
                       (run.root / "reference-revised.txt").read_text().strip()])
    paragraphs.append("## 同一问题、同一写作指令的模型试验")
    for stage in ("screening", "replication"):
        table = load(run.root / "private" / (stage + ".json"))
        for key, row in sorted(table["results"].items()):
            call = load(run.root / "calls" / (key + ".json"))
            label = "初选" if stage == "screening" else "复测 " + str(1 + int(key.split("_")[1]))
            ranks = " / ".join(map(str, row["ranks"]))
            paragraphs.extend(["### " + call["request"]["model"] + " · " + label,
                               f"三位读者名次 {ranks}，共 {row['words']} 词。",
                               call["output"].strip(), "核查意见　" + table["votes"]["author_scientist"][key]["reason"]])
    return "\n\n".join(paragraphs) + "\n"


def audit(root, partial=False, export=None):
    run = Sessions(root)
    run.source = Pilot(root).source
    counts = verify_receipts(run)
    if partial:
        return
    if not counts == Counter(dict(models=25, practice=2, drafts=4, workflow=4, probe=7,
                                  reference=4, **{k: 11 for k in ROUTES})):
        raise ValueError("Unexpected number of assignments")
    trial(run, "repeat")
    compare(run, "drafts")
    compare(run, "workflow")
    probe(run, "compare")
    for edition in ("reference", "reference-revised"):
        print(edition, verify(run, edition))
    for group in ROUTES:
        result = load(run.root / "private" / (group + "-result.json"))
        print(group, result["status"], digest(result["abstract"]))
    if export:
        with export.open("x", encoding="utf8") as stream:
            stream.write(manuscripts(run))
    print("Offline replay complete. This checks provenance, not publication quality.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root")
    parser.add_argument("--partial", action="store_true")
    parser.add_argument("--export", type=Path)
    args = parser.parse_args()
    audit(args.root, args.partial, args.export)
