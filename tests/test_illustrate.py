import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"skills/academic-writer/scripts"))
import illustrate as art


class Artwork(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)

    def test_designer_must_open_every_page(self):
        path = self.root/"Page.png"
        path.write_bytes(b"page fixture")
        def respond(job, work):
            log = [{"conversation_id":"id","init":{"model":job["route"]["model"]}},
                   {"step_update":{"step_type":"tool","tool_name":"read_file","state":"DONE",
                                   "tool_info":{"parameters":{"Path":str(path)}}}},
                   {"result":{"status":"SUCCESS","conversation_id":"id","response":"layout"}}]
            (work.parent/"events.jsonl").write_text("\n".join(map(json.dumps, log)))
            with self.assertRaises(ValueError):
                art.visual_reply(log[:1]+log[2:],job)
            return log
        with patch.object(art,"designer",side_effect=respond) as fn:
            for live in (True,False):
                self.assertEqual(art.inspect(self.root,[path],"topic",live)[1],"layout")
            self.assertEqual(fn.call_count,1)
            path.write_bytes(b"changed")
            with self.assertRaises(ValueError):
                art.inspect(self.root,[path],"topic",False)

    def test_no_data_mode_does_not_request_evidence(self):
        with patch.object(art,"stage") as fn:
            art.produce(self.root,"design",[],False)
            self.assertIn("CONCEPT ONLY",fn.call_args.args[3])
            self.assertIn("empty",fn.call_args.args[3])

    def test_receipt_without_art_is_not_delivery(self):
        with self.assertRaises(ValueError):
            art.artifacts(self.root,True)
        with self.assertRaises(ValueError):
            art.source_only(self.root,"design",None,False)
        with self.assertRaises(ValueError):
            art.inspect(self.root,[],"topic",False)

    def test_explicit_local_render_and_no_overwrite(self):
        def reply(cmd,work,prompt):
            source = """from pathlib import Path
for n,s in [('concept.pdf',b'%PDF'),('concept.svg',b'<svg/>'),('concept.png',b'\\x89PNG'),('caption.txt',b'caption')]:
    Path(n).write_bytes(s)
"""
            log = [{"type":"thread.started","thread_id":"abc"},
                   {"type":"item.completed","item":{"type":"agent_message","text":source}},
                   {"type":"turn.completed"}]
            (work.parent/"events.jsonl").write_text("\n".join(map(json.dumps, log)))
            return log
        with patch.object(art,"invoke",side_effect=reply):
            source=art.source_only(self.root,"design",None,True)
            self.assertEqual(source,art.source_only(self.root,"design",None,False))
        with self.assertRaises(ValueError):
            art.render(self.root,"changed")
        out=art.render(self.root,art.checksum(source))
        self.assertTrue((out/"manifest.json").exists())
        with self.assertRaises(FileExistsError):
            art.render(self.root,art.checksum(source))
        with self.assertRaises(ValueError):
            art.artifacts(out,True)
