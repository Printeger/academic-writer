"""Offline tests exercise data separation and adjudication, not quality."""
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import abstract_eval as ev
import abstract_score as score
from pilot_calls import Pilot, save
from write_abstracts import KEYS
import routing
import agy_text


class BlindTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.p = Pilot.__new__(Pilot)
        self.p.root, self.p.authorized = self.root, True

    def fixtures(self):
        def native(role, mode, model, brief, **kwargs):
            job = routing.request(role, mode, model, brief)
            output = "Some simulated prose </script>."
            return dict(routing._binding(job, output), session_id="private-" + brief,
                        backend="native", reported_effort=None, reported_model=model), output
        with patch.object(agy_text, "execute", side_effect=native):
            for k in KEYS:
                self.p.call(k + "-final", "abstract_writer" if k.endswith("C") else "editor", "secret-" + k)

    def test_crossed_order(self):
        for seed in range(30):
            groups = ev.assignment(seed)
            self.assertEqual(groups, ev.assignment(seed))
            self.assertEqual(set().union(*(set(g.values()) for g in groups)), set(KEYS))
            self.assertEqual(len(set().union(*groups)), 9)
            for pos in range(3):
                self.assertEqual({list(g.values())[pos][1] for g in groups}, set("ABC"))

    def test_first_read_only(self):
        text = "Copy"
        result = {k: "answer" for k in ev.RECALL}
        with patch.object(self.p, "call", return_value=json.dumps(result)) as call:
            ev.recall(self.p, "codex", "private", text)
            self.assertNotIn("private", call.call_args.args[-1])
            self.assertTrue(call.call_args.args[-1].endswith(text))
        with self.assertRaises(FileNotFoundError):
            ev.rank(self.p, "codex", {"alias": "1A"})

    def test_ui_and_import(self):
        self.fixtures()
        page = ev.emit(self.root).read_text()
        self.assertEqual(page.count("</script>"), 1)
        for marker in ("secret-", "private-", "abstract_writer", "receipt", "requested_model"):
            self.assertNotIn(marker, page)
        groups = ev.layout(self.root, "human")
        response = dict(packet=ev.packet(self.root)["packet"],
                        reads={a: dict.fromkeys(ev.RECALL, "x") for g in groups for a in g},
                        votes=[dict(ranks=dict.fromkeys(g, 1), reject_all=i == 1, reason="x")
                               for i, g in enumerate(groups)])
        save(self.root / "bad.json", dict(response, packet="wrong"))
        with self.assertRaises(ValueError):
            ev.human_import(self.root, self.root / "bad.json")
        path = self.root / "votes.json"
        save(path, response)
        ev.human_import(self.root, path)
        self.assertEqual(score.reader_records(self.root, "human")[0]["CA"], ["tie", "reject", "tie"])
        with self.assertRaises(FileExistsError):
            ev.human_import(self.root, path)
        self.assertEqual(score.summary(self.root)["decision"], "OPEN")

    def test_decision(self):
        w = dict.fromkeys(KEYS, 170)
        f = dict.fromkeys(KEYS, False)
        h = dict(recall=dict(C=2, B=1), pairs=dict(CA=["win", "tie", "win"], CB=["win", "win", "loss"]))
        self.assertEqual(score.decision(f, w, None), "OPEN")
        self.assertEqual(score.decision(f, {}, h), "OPEN")
        self.assertEqual(score.decision(f, w, h), "PASS")
        self.assertEqual(score.decision(f, dict(w, **{"3C": 201}), h), "FAIL")
        self.assertEqual(score.decision(dict(f, **{"1C": True}), w, h), "FAIL")
        h["pairs"]["CA"][0] = "tie"
        self.assertEqual(score.decision(f, w, h), "FAIL")

    def test_malformed(self):
        with self.assertRaises(ValueError):
            ev.check_rank(dict(ranks={"x": True}, reject_all=False, reason="tie"), {"x": "1A"})
        with self.assertRaises(ValueError):
            ev.check_recall({"idea": "x"})
        with self.assertRaises(ValueError):
            score.validate_audit({"x": {"major": "no"}}, {"x"}, "major")
        self.assertEqual(score.summary(self.root)["planned"], 9)
        self.assertEqual(score.summary(self.root)["delivered"], 0)
