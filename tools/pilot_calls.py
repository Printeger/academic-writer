"""Preserve the original IAP pilot with its frozen routing table."""
import json
import sys
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1] / "skills" / "academic-writer"
sys.path.insert(0, str(SKILL / "scripts"))
from author_calls import Sessions, digest, encode, load, save


class Pilot(Sessions):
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

    def model_for(self, key, role, spec):
        return ("gemini-4-neon-" + spec["effort"] if spec["provider"] == "gemini"
                else self.codex_model(key))
