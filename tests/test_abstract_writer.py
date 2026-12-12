"""Offline adversarial cases. No generated prose is used as behavioral evidence."""
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from write_abstracts import iap_brief, write
from pilot_calls import Pilot, encode
import agy_text
import routing
import abstract_writer


def fixture():
    return iap_brief(dict(position="question", venue="test", audience="test", voice="test",
                          revision="test", exemplars=[dict(source="test", scope="excerpt", text="Example")]))


class AuthorTests(unittest.TestCase):
    def test_author_material(self):
        data = fixture()
        raw = abstract_writer.compose(data)
        self.assertEqual(json.loads(raw)["material"], data)
        self.assertIn("7 of 20", raw)
        self.assertIn("Example", raw)
        self.assertIn("Abstract Writer", abstract_writer.author_request(raw))
        with self.assertRaises(ValueError):
            abstract_writer.compose(data, draft="old")
        self.assertEqual(json.loads(abstract_writer.compose(data, draft="old", feedback="note"))["review"], "note")

    def test_chief_cannot_take_the_author_slot(self):
        packet = abstract_writer.editor_request(fixture())
        self.assertNotIn("draft", json.loads(packet))
        preview = routing.request("chief_editor", "main", None, packet)
        self.assertEqual((preview["provider"], preview["effort"]), ("gemini", "high"))
        self.assertNotEqual(preview["instructions"],
                            routing.request("editor", "main", None, packet)["instructions"])

    def test_no_leaks_or_orphans(self):
        for mutate in (lambda d: d.update(log="full log"),
                       lambda d: d["claims"][0].update(gold="prior answer"),
                       lambda d: d["evidence"].pop(),
                       lambda d: d["boundaries"].pop(),
                       lambda d: d["evidence"][0].update(source=" "),
                       lambda d: d["exemplars"].clear(),
                       lambda d: d["claims"].append(d["claims"][0])):
            data = fixture()
            mutate(data)
            with self.assertRaises(ValueError):
                abstract_writer.compose(data)

    def test_role_isolation(self):
        class Fake:
            def call(self, key, role, packet):
                return role, packet
        b, raw = write(Fake(), "1B", fixture(), "draft")
        c, author = write(Fake(), "1C", fixture(), "draft")
        self.assertEqual((b, c), ("editor", "abstract_writer"))
        self.assertEqual(abstract_writer.author_request(raw), author)

    def test_preflight_and_native_receipt(self):
        with self.assertRaises(ValueError):
            agy_text.execute("abstract_writer", "main", "model", "brief")
        with self.assertRaises(ValueError):
            agy_text.execute("scientist", "main", "model", "brief", authorized=True)
        job = routing.request("abstract_writer", "main", "model", "brief")
        start = dict(event="init", conversation_id="sid", init=dict(model="model"))
        end = dict(event="result", result=dict(conversation_id="sid", num_turns=1,
                                              status="SUCCESS", response="prose"))
        receipt, out = agy_text.parse_stream(job, encode(start) + "\n" + encode(end))
        self.assertEqual(out, "prose")
        self.assertIsNone(receipt["reported_effort"])
        for bad in (dict(start, init=dict(model="other")), dict(start, conversation_id="x")):
            with self.assertRaises(ValueError):
                agy_text.parse_stream(job, encode(bad) + "\n" + encode(end))
        with self.assertRaises(ValueError):
            agy_text.parse_stream(job, "\n".join(map(encode, [start, dict(event="tool"), end])))

    def test_concurrent_recovery_does_not_redraft(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Pilot.__new__(Pilot)
            p.root, p.authorized = Path(tmp), True
            with patch.object(p, "_call", side_effect=lambda *args: p.call(*args)) as run:
                with self.assertRaisesRegex(ValueError, "already in progress"):
                    p.call("same", "editor", "same")
                self.assertEqual(run.call_count, 1)
            self.assertFalse(list((p.root / "active").iterdir()))

    def test_no_reused_session_or_stale_resume(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Pilot.__new__(Pilot)
            p.root, p.authorized = Path(tmp), True
            def native(role, mode, model, brief, **kwargs):
                job = routing.request(role, mode, model, brief)
                return dict(routing._binding(job, "result"), session_id="same", backend="native",
                            reported_effort=None, reported_model=model), "result"
            with patch.object(agy_text, "execute", side_effect=native) as run:
                p.call("first", "editor", "example")
                self.assertEqual(p.call("first", "editor", "example"), "result")
                self.assertEqual(run.call_count, 1)
                with self.assertRaises(ValueError):
                    p.call("first", "editor", "changed")
                with self.assertRaises(FileExistsError):
                    p.call("second", "editor", "example")
