import importlib.util
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

SKILL = Path(os.getenv("ACADEMIC_WRITER_SKILL_DIR",Path(__file__).resolve().parents[1]/"skills/academic-writer"))
sys.path.insert(0,str(SKILL/"scripts"))
from author_calls import load
from review_round import review, validate, ROLES, import_local, render_pages
from review_actions import plan,revise,assignments,check,chair,draft,verify_numbers
from illustrate import checksum

HAS_PDF = importlib.util.find_spec("pymupdf") is not None
if HAS_PDF:
    import pymupdf as pdf
    from review_markup import publish


def comment(id="A-01",quote="This example",page=1):
    return dict(id=id,job=id[0],title="逻辑",why="前提 <script> 不清楚",suggest="先交代条件",
                page=page,kind="change",quote=quote)


class Decisions(unittest.TestCase):
    def test_deleted_metric_between_source_lines(self):
        target = dict(action="REFINE",original="ranged from 0.99 to 3.78 m online and from 0.80 to")
        paper = dict(targets=dict(abstract=target))
        edits = dict(abstract="ranged from 0.99 to")
        with self.assertRaisesRegex(ValueError,"3.78"):
            verify_numbers(paper,edits,{})
        verify_numbers(paper,edits,dict(abstract={"0.80":"move comparison","3.78":"move comparison"}))
        with self.assertRaises(ValueError):
            verify_numbers(paper,edits,dict(abstract={"0.80":"missing other value"}))
        verify_numbers(paper,dict(abstract=target["original"]),{})

    def test_require_concrete_action(self):
        validate(dict(summary="ok",comments=[comment()]),[1],False)
        for item in (comment(page=2),dict(comment(),kind="reject"),dict(comment(),suggest=""),
                     dict(comment(),box=[-1,9,15,87])):
            with self.assertRaises(ValueError):
                validate(dict(summary="ok",comments=[item]),[1],True)

    def test_require_real_edits_and_complete_coverage(self):
        record = dict(comments=[comment()])
        paper = dict(targets=dict(intro=dict(action="REFINE",original="old")))
        good = dict(decision="accept",targets=["intro"],reason="reader")
        for choice in ({}, {"A-01":dict(good,targets=[])}, {"A-01":dict(good,decision="keep")},
                       {"A-01":dict(good,targets=["other"])},{"A-01":good,"B":good}):
            with self.assertRaises(ValueError):
                plan(record,choice,paper,{"intro":"new"})
        with self.assertRaises(ValueError):
            plan(record,{"A-01":good},paper,{"intro":"old"})

    def test_trace_and_recheck_only_accepted(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)/"src"
            root.mkdir()
            (root/"a.md").write_text("Test sentence.")
            spec = dict(read={"a.md":[]},goal="clarify",targets={"one":["a.md",1,1,"narrative_author","REFINE"]})
            record = dict(source="fixed",language="English",comments=[comment(),comment("L-01")])
            choices = {"A-01":dict(decision="adapt",reason="clarify",targets=["one"]),
                       "L-01":dict(decision="keep",reason="intent")}
            folder = root.parent/"output"
            revise(record,root,spec,dict(one="Better sentence."),choices,folder)
            self.assertIn("A-01", (folder/"review.html").read_text())
            self.assertEqual(list(check(record,folder,None)["assignments"]),["A"])
            (folder/"manuscript/a.md").write_text("later change")
            with self.assertRaisesRegex(ValueError,"Changed source"):
                assignments(record,folder)


@unittest.skipUnless(HAS_PDF,"Install PyMuPDF")
class Paper(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.doc = self.root/"sample.pdf"
        self.dest = self.root/"out"
        d = pdf.open()
        p = d.new_page()
        p.insert_text((50,90),"This example starts here.\nRepeated word. Repeated word.")
        p.add_text_annot((38,60),"Existing")
        p = d.new_page()
        p.insert_text((55,75),"Another paragraph.")
        p.set_rotation(90)
        d.new_page()
        d.save(self.doc)
        d.close()
        self.record = dict(source=checksum(self.doc),pages=3,first="First",reviews=[
            dict(job=k,role=r[0],name=r[1],color=r[2],summary="Good",pages=[1,2,3])
            for k,r in ROLES.items()],comments=[comment()])

    def test_offline_preview_never_dispatches(self):
        with patch("review_round.ReviewSessions.call",side_effect=AssertionError), \
             patch("illustrate.stage",side_effect=AssertionError):
            plan = review(self.doc,self.dest)
            self.assertEqual(plan["no_text"],[3])
            self.assertEqual(len(plan["assignments"]),7)
            with self.assertRaisesRegex(ValueError,"Missing revision"):
                review(self.doc,self.dest,replay=True)
            self.assertFalse(self.dest.exists())

    def test_local_identity_and_preview_pixels(self):
        local = dict(W=dict(summary="Keep voice",pages=[1],comments=[comment()]))
        with patch("review_round.ReviewSessions.call",side_effect=AssertionError):
            self.assertEqual(import_local(self.doc,self.dest,local,"English")["sessions"],0)
            record = load(self.dest/"round.json")
            self.assertNotIn("independent readings",chair(record,None)["task"])
            self.assertEqual(record["comments"][0]["id"],"W-01")
            self.assertIn("本地",record["reviews"][0]["name"])
            images = render_pages(self.doc,self.root,[2])
            self.assertEqual(images[0].name,"page-2.png")
            self.assertEqual(pdf.Pixmap(str(images[0])).width,1684)

    def test_visual_recheck_needs_actual_revised_page(self):
        root = self.root/"src"
        root.mkdir()
        (root/"a.md").write_text("Before")
        spec = dict(read={"a.md":[]},goal="clarify",targets={"one":["a.md",1,1,"narrative_author","REFINE"]})
        self.record.update(comments=[comment("V-01")],language="English")
        choices = {"V-01":dict(decision="accept",reason="label",targets=["one"])}
        preview = draft(self.record,root,spec,choices,None)
        self.assertEqual(preview["writers"],["narrative_author"])
        revise(self.record,root,spec,dict(one="After"),choices,self.dest)
        self.assertEqual(len(check(self.record,self.dest,None)["visual_manual"]),1)
        (self.dest/"clean.pdf").write_bytes(self.doc.read_bytes())
        with self.assertRaisesRegex(ValueError,"valid revised pages"):
            check(self.record,self.dest,None,{"V":[4]})
        job = check(self.record,self.dest,None,{"V":[2]})
        self.assertEqual(job["assignments"]["V"]["revised_pages"],["page-2.png"])
        self.assertEqual(job["visual_manual"],[])

    def test_ambiguous_or_missing_and_repaired(self):
        self.record.update(comments=[comment(quote="Repeated word"),comment("R-01","absent")])
        self.assertEqual(publish(self.doc,self.record,self.dest),(0,2))
        self.assertEqual(publish(self.doc,self.record,self.root/"next",{
            "A-01":[dict(page=1,quote="Repeated word",occurrence=2)],
            "R-01":[dict(page=2,quote="Another paragraph")]}),(2,0))
        with pdf.open(self.root/"next/review.pdf") as marked:
            page = marked[0]
            self.assertTrue(list(page.annots())[1].rect.intersects(page.search_for("Repeated")[1]))

    def test_annotate_seven_colors_overlap_and_existing(self):
        self.record["comments"] = [comment(k+"-01") for k in ROLES]
        self.assertEqual(publish(self.doc,self.record,self.dest),(7,0))
        self.assertEqual(checksum(self.doc),self.record["source"])
        with pdf.open(self.dest/"review.pdf") as marked:
            p = marked[0]
            notes = list(p.annots())
            self.assertEqual(notes[0].info["content"],"Existing")
            self.assertEqual(len(set(tuple(a.colors["stroke"]) for a in notes[1:])),7)
            self.assertEqual(notes[2].type[1],"Underline")
            self.assertEqual(notes[3].type[1],"Text")
            self.assertIn("This example",notes[3].info["content"])
            self.assertFalse(notes[3].rect.intersects(notes[4].rect))
        self.assertNotIn("前提 <script>",(self.dest/"review.html").read_text())

    def test_multi_page_and_no_text_region(self):
        self.record["comments"].append(dict(comment("V-01",page=3),box=[50,50,400,500]))
        self.assertEqual(publish(self.doc,self.record,self.dest,{"A-01":[
            dict(page=1,quote="example starts here. Repeated"),dict(page=2,quote="Another")]}),(3,0))
        self.assertEqual(load(self.dest/"locations.json")["placed"][-1]["annotation"],"Square")

    def test_stale_or_duplicate(self):
        self.record["comments"].append(comment())
        with self.assertRaisesRegex(ValueError,"Duplicate"):
            publish(self.doc,self.record,self.dest)
        self.record.update(source="wrong")
        with self.assertRaisesRegex(ValueError,"changed"):
            publish(self.doc,self.record,self.dest)
        self.assertFalse(self.dest.exists())
