"""Protocol regression tests with fixtures, separate from live manuscript evaluation."""
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from author_trial import select, MODELS
from pilot_calls import Sessions, load, encode
import author_cases
import author_eval
import authorship as studio
import routing


class Authorship(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.runbook = Sessions(self.root, authorized=True)
        self.data = dict(audience="engineers", format=studio.FORMAT, question="choose",
                         author_facts={"failure": "two exceptions"},
                         claim_conditions={"trial": "simulation"}, audit_only={"M": "HIDDEN"})

    def test_identical_trial_voice_pinned_routes(self):
        instructions = set()
        routes = set()
        for role in MODELS:
            spec = routing.request(role, "main", None, "paper")
            instructions.add(spec["instructions"])
            routes.add(self.runbook.model_for(role, role, spec))
            with self.assertRaises(ValueError):
                routing.request(role, "main", "other-model", "paper")
        self.assertEqual((len(routes), len(instructions)), (8, 1))

    def test_blind_and_author_separation(self):
        with patch.object(self.runbook, "call", return_value="candidate") as fn:
            drafts = studio.drafts(self.runbook, self.data)
            self.assertEqual(len(fn.call_args_list), 3)
            for call in fn.call_args_list:
                self.assertIn("two exceptions", call.args[2])
                self.assertNotIn("HIDDEN", call.args[2])
            fn.return_value = '{"pick":"P1","reader_question":"a","expected_evidence":"b","reason":"c"}'
            studio.pick(self.runbook, self.data, "test", drafts)
            self.assertEqual(set(json.loads(fn.call_args.args[2])), {"task","audience","candidates"})
        with self.assertRaises(ValueError):
            studio.public(dict(self.data, prescribed_answer="bad"))
        with self.assertRaises(ValueError):
            studio.blind(self.runbook, "test-chief", dict(drafts, extra="something"))

    def test_reject_all(self):
        with patch.object(self.runbook, "call", return_value='{"pick":null}'):
            with self.assertRaisesRegex(ValueError, "No editorial"):
                studio.pick(self.runbook, self.data, "empty", {"0": "one"})

    def test_no_method_inflation(self):
        detail = dict(kind="detail", span="stop", meaning="THRESHOLD", source="table")
        major = dict(kind="boundary", span="all", meaning="only bypass", source="figure", rewrite="x")
        self.assertEqual(studio.repairs(dict(issues=[detail, major]), "all stop"),
                         [dict(span="all", meaning="only bypass", source="figure")])
        with self.assertRaises(ValueError):
            studio.repairs(dict(issues=[major]), "other wording")

    def test_final_veto_and_ownership(self):
        def respond(key, role, packet):
            if key.endswith("critic"):
                self.assertNotIn("HIDDEN", packet)
                return encode(dict(retained="", stumble="", expendable=""))
            if key.endswith("revision"):
                self.assertEqual(role, "inventor")
                self.assertNotIn("HIDDEN", packet)
                return "all"
            if key.endswith("memo"):
                return "explanation"
            if key.endswith("alignment"):
                return encode(dict(status="ready", reason="ok", evidence_location="R"))
            self.assertIn("HIDDEN", packet)
            if key.endswith("verify"):
                return encode(dict(issues=[dict(kind="error", span="all", meaning="some", source="Fig")]))
            return '{"issues":[]}'
        with patch.object(self.runbook, "call", side_effect=respond):
            result = studio.finish(self.runbook, self.data, "m", "initial", "inventor", {})
        self.assertEqual(result["status"], "revise")
        self.assertEqual(result["original"], "initial")

    def test_lesson_sequence_and_case_scope(self):
        with patch.object(self.runbook, "call", return_value="test") as fn:
            studio.exercise(self.runbook, ["caption"], dict(source="doi", text="original"))
            self.assertNotIn("original", fn.call_args_list[0].args[2])
            self.assertIn("original", fn.call_args_list[1].args[2])
        case = {key: key for key in author_cases.FIELDS}
        with self.assertRaises(ValueError):
            author_cases.remember(self.root, case)
        path = author_cases.remember(self.root, case, True)
        self.assertEqual([case], list(author_cases.recall(self.root, "genre", "issue")))
        self.assertEqual([], list(author_cases.recall(self.root, "different", "issue")))
        path.write_text(encode(dict(case, genre="edited")))
        with self.assertRaises(ValueError):
            list(author_cases.recall(self.root, "genre", "issue"))

    def test_ineligible_winner_and_tie(self):
        texts = dict(a="wrong", b="ok", c="ok", d="ok", e="a "*201)
        votes = {r: dict(order=list(texts)) for r in studio.READERS}
        votes["general_reader"]["order"] = list("acbde")
        votes["field_reader"]["order"] = list("abdce")
        votes["author_scientist"] = {k: dict(major=k=="a") for k in texts}
        result = author_eval.tabulate(texts, votes)
        self.assertEqual(select(result), list("bcd"))
        del result["b"]
        with self.assertRaises(ValueError):
            select(result)

    def test_offline_does_not_dispatch(self):
        with self.assertRaises(ValueError):
            Sessions(self.root).call("test", "inventor", "text")
        self.assertFalse(list(self.root.iterdir()))

    def test_retelling_drops_the_catalogue(self):
        note = dict(idea="one idea", question="why", test="Fig", conditions="two exceptions",
                    discard="other work")
        with patch.object(self.runbook, "call", side_effect=[encode(note), "result"]) as fn:
            self.assertEqual(studio.retell(self.runbook, self.data), "result")
            packet = fn.call_args.args[2]
            self.assertNotIn("other work", packet)
            self.assertNotIn("author_facts", packet)
            self.assertNotIn("HIDDEN", packet)
            self.assertIn("two exceptions", packet)

    def test_reader_isolation_and_response(self):
        from author_compare import reader_page, human
        lookup, edition = reader_page(self.runbook, {"control":"</script>", "fixed":"hello"}, {"body":"source"})
        raw = (self.root/"reader.html").read_text()
        self.assertEqual(raw.count("</script>"), 1)
        self.assertNotIn('"control"', raw)
        vote = dict(picks=[], edition=edition, reason="decline", support="missing",
                    answers=[dict(id=k, idea="test", expect="Fig") for k in lookup])
        self.assertEqual(human(vote, lookup, edition)["selected"], [])
        self.assertEqual(len(human(dict(vote, picks=list(lookup)), lookup, edition)["selected"]), 2)
        for patch_ in [dict(edition="other"), dict(answers=[]), dict(picks=["P8"])]:
            with self.assertRaises(ValueError):
                human(dict(vote, **patch_), lookup, edition)

    def test_supplement_bound_to_actual_rejection(self):
        from iap_authors import assignment
        from pilot_calls import digest, save
        response = '{"pick":null,"reason":"No fit"}'
        texts = {"0": "first", "1": "second"}
        with patch.object(self.runbook, "call", return_value=response) as fn:
            with self.assertRaises(studio.Declined):
                assignment(self.runbook, "control", self.data, texts)
            save(self.root/"private"/"control-supplement.json",
                 dict(response=digest(response), id="P1", reason="Illustration"))
            selected, decision = assignment(self.runbook, "control", self.data, texts)
            self.assertIn(selected, texts)
            self.assertIsNone(decision["pick"])
            with self.assertRaises(studio.Declined):
                studio.pick(self.runbook, self.data, "control", texts)
            fn.return_value = '{"pick":null,"reason":"Changed"}'
            with self.assertRaisesRegex(ValueError, "Unrelated"):
                assignment(self.runbook, "control", self.data, texts)
            fn.return_value = '{}'
            with self.assertRaisesRegex(ValueError, "Missing selection"):
                studio.pick(self.runbook, self.data, "control", texts)
