"""Test word alignment separately from rendered PDF annotations."""
import importlib.util
import json
import os
from pathlib import Path
import shutil
import sys
import tempfile
import unittest

SKILL = Path(os.getenv("ACADEMIC_WRITER_SKILL_DIR", Path(__file__).resolve().parents[1]/"skills/academic-writer"))
sys.path.insert(0, str(SKILL/"scripts"))
import review_pdf
import revision_patch
from word_review import decorate, ranges, reasons_for


def blue(before, after, tex=True):
    return [after[a:b] for a,b in ranges(before,after,tex)]


class Words(unittest.TestCase):
    def test_unchanged_units_and_repeated_words(self):
        self.assertEqual(blue("The time was 8 ms.", "The mean time was 6 ms."), ["mean","6"])
        self.assertEqual(blue("One word.", "One word word."), ["word"])
        self.assertEqual(blue("Figure 3", "Figure 4"), ["4"])
        self.assertEqual(blue("局部误差降低", "局部定位误差降低",False),["定","位"])

    def test_opaque_tokens(self):
        tail = (r" \cite{abc} $x$ \ref{sec:x} \eqblock{a}{\frac{x}{y}}"
                r" \begin{align}x &= y\end{align} % comment")
        self.assertEqual(blue("", "New"+tail), ["New"])
        self.assertEqual(blue("Read"+tail, "Read this"+tail), ["this"])

    def test_reordering_and_deletion(self):
        self.assertEqual(blue("Local motion. Global pose.", "Global pose. Local motion."), [])
        notes = []
        marked, web = decorate("a","We use a very short window.","We use a short window.",
                               "Remove an imprecise intensifier.",notes,True)
        self.assertIn(r"\textcolor{AWedit1}{short}",marked)
        self.assertFalse(notes[0]["blue"])
        self.assertNotIn('class="blue"',web)

    def test_ambiguous_or_split_anchor(self):
        for anchor in ("word","absent"):
            with self.assertRaises(ValueError):
                reasons_for("word and word", [{"at":"","why":"a"},{"at":anchor,"why":"b"}])
        with self.assertRaises(ValueError):
            decorate("i","","reading",[{"at":"","why":"a"},{"at":"ing","why":"b"}],[],True)


def target(name, index, value, action="REFINE"):
    return dict(file=name,start=index,end=index,original=value,action=action)


class Edition(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.out = Path(tmp.name)/"out"
        self.src = Path(tmp.name)/"src"
        self.src.mkdir()

    def test_full_plain_text_and_clean_opt_out(self):
        (self.src/"note.md").write_text("<test>\nOne phrase.\nEnd.")
        args = (self.src,dict(targets={"i":target("note.md",2,"One phrase.")}),
                {"i":"One new phrase."},{})
        revision_patch.apply(*args,self.out,reasons={"i":"Clarify."})
        web = (self.out/"review.html").read_text()
        self.assertIn("&lt;test&gt;",web)
        self.assertIn('One <span class="blue">new</span> phrase.',web)
        self.assertIn("End.",web)
        self.assertIn("Clarify.",web)
        simple = self.out.parent/"simple"
        revision_patch.apply(*args,simple,clean_only=True)
        self.assertFalse((simple/"review.html").exists())
        self.assertEqual((simple/"manuscript/note.md").read_text(),"<test>\nOne new phrase.\nEnd.")

    def test_insert_and_move(self):
        (self.src/"main.tex").write_text(
            "\\documentclass{article}\n\\begin{document}\nAnchor.\nMove here.\nEnd.\n\\end{document}\n")
        paper = dict(targets={"keep":target("main.tex",3,"Anchor.","KEEP"),
                              "relocate":target("main.tex",4,"Move here.","MOVE"),
                              "insert":target("main.tex",5,"End.","INSERT")})
        revision_patch.apply(self.src,paper,{"insert":"New idea."},{"relocate":"keep"},
                             self.out,reasons={"relocate":"Set context.","insert":"Add motivation."})
        clean = (self.out/"manuscript/main.tex").read_text()
        self.assertIn("Move here.\nAnchor.\nNew idea.\nEnd.",clean)
        marked = (self.out/"marked/main.tex").read_text()
        self.assertIn(r"\colorlet{AWedit1}{black}",marked)
        self.assertIn(r"\textcolor{AWedit2}{New idea}",marked)
        self.assertNotIn("AWedit",clean)

    def prepare(self, reasons):
        (self.src/"main.tex").write_text(
            "\\documentclass{article}\\begin{document}\n\\input{body}\n\\end{document}\n")
        original = ["We use a short interval.", "We use a small interval.",
                    r"Old time.\newpage Old time.", "The very last item."]
        (self.src/"body.tex").write_text("\n".join(original)+"\n")
        paper = dict(targets={str(i):target("body.tex",i+1,v) for i,v in enumerate(original)})
        edits = {"0":"We use a fixed interval.", "1":"We use a fixed interval.",
                 "2":r"New time.\newpage New time.", "3":"The last item."}
        revision_patch.apply(self.src,paper,edits,{},self.out,reasons=reasons)

    @unittest.skipUnless(shutil.which("latexmk") and shutil.which("pdflatex")
                         and importlib.util.find_spec("pymupdf"), "Needs TeX and PyMuPDF")
    def test_native_repeated_and_multipage(self):
        import pymupdf as pdf
        self.prepare({"0":"首处解释","1":"另一处解释","2":"跨页解释","3":"删去程度词"})
        review_pdf.build(self.out)
        with pdf.open(self.out/"clean.pdf") as clean, pdf.open(self.out/"review.pdf") as review:
            self.assertEqual(len(review),2)
            self.assertEqual([p.get_text() for p in clean],[p.get_text() for p in review])
            self.assertFalse(any(list(p.annots()) for p in clean))
            page = review[0]
            a,b,c = list(page.annots())
            self.assertEqual([n.info["content"] for n in (a,b,c)],["首处解释","另一处解释","跨页解释"])
            fixed = page.search_for("fixed")
            self.assertEqual(len(fixed),2)
            for i,note in enumerate((a,b)):
                self.assertTrue(note.rect.intersects(fixed[i]))
                self.assertFalse(note.rect.intersects(fixed[1-i]))
            second = review[1]
            self.assertEqual([n.info["content"] for n in second.annots()],["跨页解释","删去程度词"])
            a.set_info(content="作者回复")
            a.update()
            with pdf.open(stream=review.tobytes(),filetype="pdf") as edited:
                page = edited[0]
                self.assertEqual(page.first_annot.info["content"],"作者回复")
        self.assertEqual(len(json.loads((self.out/"annotations.json").read_text())),5)

    @unittest.skipUnless(shutil.which("latexmk") and shutil.which("pdflatex")
                         and importlib.util.find_spec("pymupdf"), "Needs TeX and PyMuPDF")
    def test_missing_locator(self):
        self.prepare({str(i): "Explain this change." for i in range(4)})
        body = self.out/"marked/body.tex"
        body.write_text(body.read_text().replace("AWedit1","AWrevision"))
        with self.assertRaisesRegex(ValueError,"Missing rendered anchors for"):
            review_pdf.build(self.out)
        self.assertFalse((self.out/"review.pdf").exists())

    @unittest.skipUnless(shutil.which("latexmk") and shutil.which("pdflatex"), "Needs TeX")
    def test_no_invented_explanation(self):
        self.prepare({})
        with self.assertRaisesRegex(ValueError,"editorial reason"):
            review_pdf.build(self.out)
        self.assertTrue((self.out/"clean.pdf").exists())
        self.assertTrue((self.out/"unannotated.pdf").exists())
        self.assertFalse((self.out/"review.pdf").exists())
