"""Offline behavior tests for the collaborative default."""
from pathlib import Path
import tempfile
import sys
import unittest
from unittest.mock import patch
import json

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/"tools"))
from pilot_calls import Sessions, encode
from iap_072 import inputs
import collaborate as c


class Writing(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.run = Sessions(folder.name, authorized=True)
        self.data = dict(audience="engineers", question="What changed?", format="English",
                         author_facts={"result":"Delay halved."},
                         claim_conditions={"study":"simulation"}, audit_only={"note":"PRIVATE"})

    def test_handoff_no_panel(self):
        jobs = {}
        def respond(key, role, packet):
            jobs[key] = role
            data = json.loads(packet)
            if key.startswith("draft-"):
                self.assertNotIn("PRIVATE",packet)
                self.assertIn("planned",data["task"])
                return encode(dict(intent="idea "+role,abstract="trial "+role[-6:]))
            if key == "commission":
                self.assertNotIn("PRIVATE",packet)
                self.assertNotIn("intent",packet)
                return encode(dict(pick="P2",reason="memorable",strengthen="the result",leave_out="rest"))
            if key == "compose":
                self.assertEqual(data["original"]["intent"], "idea "+role)
                self.assertEqual(data["mentor"]["reason"], "memorable")
                self.assertIn("planned",data["task"])
                return "We propose a new method."
            self.assertEqual(key,"source-check")
            self.assertIn("PRIVATE", packet)
            return '{"edits":[]}'
        with patch.object(self.run,"call",side_effect=respond):
            result=c.complete(self.run,self.data,planned=True)
        self.assertEqual(result["status"],"draft")
        self.assertEqual(set(jobs.values()), set(c.AUTHORS)|{"corresponding_author","source_scholar"})
        self.assertEqual(jobs["compose"],result["author"])
        self.assertEqual(len(jobs),6)

    def test_decline_is_protocol_error(self):
        with patch.object(self.run,"call",return_value='{"pick":null}'):
            with self.assertRaises(ValueError):
                c.choose(self.run,self.data,{"author":{"abstract":"A"}})

    def test_trusted_statement_and_local_repair(self):
        text="Delay halved. Measured in flight. An invented result."
        sources={"design":"simulation only"}
        changes=[dict(kind="environment",span="Measured in flight.",source="design",
                      evidence="simulation",replacement="Measured in simulation.",reason="Mismatch"),
                 dict(kind="invented",span="An invented result.",source="missing",
                      evidence="missing",replacement="",reason="Invented")]
        result=c.correct(text,sources,dict(edits=changes))
        self.assertEqual(result["abstract"],"Delay halved. Measured in simulation.")
        self.assertEqual(len(result["corrections"]),2)

    def test_unresolved_sources_and_repeated_span(self):
        for kind in ("unverified","citation","measurement","status"):
            edit=dict(kind=kind,span="Ref.",source="missing",evidence="missing",
                      replacement="Guess",reason="unknown")
            row=c.correct("Ref. Ref.",{},dict(edits=[edit]))
            self.assertEqual(row["abstract"],"Ref. Ref.")
            self.assertEqual(len(row["notes"]),1)
        with self.assertRaises(ValueError):
            c.correct("Strong result.",{},dict(edits=[dict(edit,kind="more_experiments")]))

    def test_protected_author_source(self):
        edit=dict(kind="invented",span="It works.",replacement="",source="missing",
                  evidence="missing",reason="no match")
        self.assertEqual(c.correct("It works. We explain why.",{"a":"It works."},
                                   dict(edits=[edit]))["corrections"],[])
