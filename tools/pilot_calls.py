"""Private, resumable call records for the abstract experiment."""
import hashlib
import json
import sys
import time
import uuid
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1] / "skills" / "academic-writer"
sys.path.insert(0, str(SKILL / "scripts"))
import agy_text
import routing


def encode(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True)


def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()


def save(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x", encoding="utf8") as handle:
        handle.write(encode(value))


def load(path):
    return json.loads(path.read_text(encoding="utf8"))


class Pilot:
    def __init__(self, root, *, authorized=False):
        self.root = Path(root).resolve()
        self.authorized = authorized
        raw = (self.root / "frozen.json").read_text()
        if digest(raw) != "9c29b8d2c91302cc5c74071b00e4d7079c03e0c60bceea1a121a7be87bbdecce":
            raise ValueError("Frozen IAP materials changed")
        self.source = json.loads(raw)

    def codex_model(self, key):
        # Fixed, disclosed amendment after repeated Sol capacity errors. No automatic fallback.
        if key == "upstream-scientist" or key in {
                "1B-check", "1C-check", "2A-check", "2B-check", "2C-check"}:
            return "gpt-6.2-sol"
        return "gpt-6.3-astra"

    def call(self, key, role, brief, mode="main"):
        # Claim before looking up the cache. A competing worker cannot spend a
        # second call on the same revision while the first one is returning.
        if not self.authorized:
            return self._call(key, role, brief, mode)
        directory = self.root / "active"
        directory.mkdir(exist_ok=True)
        lock = directory / digest(key)
        try:
            lock.mkdir()
        except FileExistsError:
            raise ValueError("Assignment already in progress: " + key) from None
        try:
            return self._call(key, role, brief, mode)
        finally:
            lock.rmdir()

    def _call(self, key, role, brief, mode):
        spec = routing.request(role, mode, None, brief)
        model = ("gemini-4-neon-" + spec["effort"] if spec["provider"] == "gemini"
                 else self.codex_model(key))
        request = routing.request(role, mode, model, brief)
        fingerprint = digest(encode(request))
        path = self.root / "calls" / (key + ".json")
        if path.exists():
            record = load(path)
            if record["fingerprint"] != fingerprint or record["request"] != request or routing.validate(
                    record["receipt"], role, mode, model, brief, record["output"]):
                raise ValueError("Stale or corrupted call: " + key)
            return record["output"].strip()
        if not self.authorized:
            raise ValueError("Live service and materials require authorization")
        start = time.monotonic()
        try:
            if spec["provider"] == "gemini":
                receipt, output = agy_text.execute(role, mode, model, brief, authorized=True)
            else:
                receipt, output = routing.execute(role, mode, model, brief, self.root,
                                                  "codex-cli", timeout=300, authorized=True)
                events = Path(receipt["record"]) / "events.jsonl"
                for line in events.read_text().splitlines():
                    event = json.loads(line)
                    if event.get("type") == "turn.completed":
                        receipt["usage"] = event.get("usage")
            save(self.root / "sessions" / (digest(receipt["session_id"]) + ".json"), key)
            save(path, dict(fingerprint=fingerprint, request=request, receipt=receipt,
                            seconds=time.monotonic() - start, output=output))
        except Exception as exc:
            save(self.root / "failures" / (key + "-" + uuid.uuid4().hex + ".json"),
                 dict(fingerprint=fingerprint, seconds=time.monotonic() - start, error=str(exc)))
            raise
        print(key, "complete", round(time.monotonic() - start, 1), flush=True)
        return output.strip()
