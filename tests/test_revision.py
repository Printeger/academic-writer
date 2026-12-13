"""Exercise the file and handoff boundaries with synthetic manuscript fragments."""
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest

SKILL = Path(os.getenv("ACADEMIC_WRITER_SKILL_DIR", Path(__file__).resolve().parents[1]/"skills/academic-writer"))
sys.path.insert(0, str(SKILL/"scripts"))
import manuscript_check as checker
import revise
import revision_patch as patch


class Revision(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.root = Path(work.name)
        self.src = self.root/"source"
        self.src.mkdir()
        self.out = self.root/"out"
        self.file = self.src/"results.tex"
        self.file.write_bytes(b"Method A took 8 ms.\r\nMethod B took 3 ms.\r\nClosing.\r\n")
        (self.src/"main.tex").write_text(r"\input{results}")
        self.spec = dict(goal="Simplify results", read={"results.tex":[]},
                         targets={"first":["results.tex",1,1,"discovery_author","REFINE"],
                                  "last":["results.tex",3,3,"narrative_author","KEEP"]})

    def apply(self, edits, moves=None):
        spec = dict(self.spec, moves=moves or {})
        patch.apply(self.src, revise.freeze(self.src,spec), edits, moves or {}, self.out)

    def test_local_diff_and_preservation(self):
        self.apply({"first":"A took 8 ms."})
        self.assertEqual((self.out/"manuscript/results.tex").read_bytes(),
                         b"A took 8 ms.\r\nMethod B took 3 ms.\r\nClosing.\r\n")
        self.assertTrue(self.file.read_text().startswith("Method A"))
        self.assertIn("+A took", (self.out/"changes.patch").read_text())
        self.assertTrue((self.out/"comparison.html").exists())
        with self.assertRaises(ValueError):
            self.apply({"first":"Test."})

    def test_scope_bounds(self):
        for key in ("last","unknown"):
            with self.assertRaises(ValueError):
                self.apply({"first":"Test", key:"not allowed"})
        for interval in ((1,3),(0,1),(1,5),(2,1)):
            self.spec["targets"]["first"][1:3] = interval
            with self.assertRaises(ValueError):
                revise.freeze(self.src,self.spec)

    def test_data_minimization_and_stale_source(self):
        self.spec["read"]["results.tex"] = [1,1]
        del self.spec["targets"]["last"]
        paper = revise.freeze(self.src,self.spec)
        self.assertNotIn("Closing", json.dumps(paper))
        run = revise.Sessions(self.root,authorized=True)
        revise.bind(run,"edition",paper)
        self.file.write_text("Other data.")
        with self.assertRaises(ValueError):
            revise.bind(run,"edition",revise.freeze(self.src,self.spec))

    def test_outside_and_symlink(self):
        outside = self.root/"extra.tex"
        outside.write_text("Private")
        for name in ("../extra.tex",str(outside)):
            with self.assertRaises(ValueError):
                revise.freeze(self.src, dict(self.spec,read={name:[]}))
        (self.src/"link").symlink_to(outside)
        with self.assertRaises(ValueError):
            self.apply({"first":"Replacement"})
        self.assertFalse(self.out.exists())

    def test_noop_rejected(self):
        with self.assertRaises(ValueError):
            self.apply({"first":"Method A took 8 ms."})

    def test_structural_damage(self):
        for original in (r"Study \cite{a}",r"$a=b$",r"See \ref{eq:x}"):
            self.file.write_text(original+"\nSecond.\nThird.")
            with self.assertRaises(ValueError):
                self.apply({"first":"Omitted."})
        with self.assertRaises(ValueError):
            self.apply({"first":r"See \ref{eq:x}\input{unknown}"})

    def test_tex_ranges_retain_signs_and_percent_units(self):
        inv=checker.inventory(r"0.80--1.87 m, -3---1 m, 40.3\%")
        self.assertEqual(dict(inv["numbers"]),{"0.80":1,"1.87":1,"-3":1,"-1":1,"40.3":1})
        self.assertIn("40.3 %",inv["measurements"])
        self.assertIn("-1 m",inv["measurements"])

    def test_multiline_formula_and_macro_protection(self):
        self.assertEqual(patch.protected("$a+\nb$"),patch.protected("$a+b$"))
        self.assertNotEqual(patch.protected(r"$\B T$"),patch.protected(r"$\BT$"))
        self.assertNotEqual(patch.protected(r"\eqblock{1}{x_{12}=3}"),
                            patch.protected(r"\eqblock{1}{x_{12}=4}"))
        with self.assertRaises(ValueError):
            patch.protected(r"\eqblock{1}{x_{12}=3")

    def test_insert_and_move(self):
        self.spec["targets"]["first"][4] = "MOVE"
        self.spec["targets"]["addition"] = ["results.tex",2,2,"narrative_author","INSERT"]
        self.apply({"addition":"Intro."},{"first":"last"})
        self.assertEqual((self.out/"manuscript/results.tex").read_text(),
                         "Intro.\nMethod B took 3 ms.\nMethod A took 8 ms.\nClosing.\n")

    def test_continuity_window_never_reintroduces_excluded_text(self):
        self.spec["read"]["results.tex"]=[2,3]
        self.spec["targets"].pop("first")
        context = revise.boundaries(revise.freeze(self.src,self.spec),self.spec)
        self.assertEqual(context["last"],dict(before="Method B took 3 ms.",after=""))

    def test_cli_offline_inputs_and_local_handoff(self):
        import subprocess
        spec, note, edits, run = [self.root/name for name in ("scope.json","note","edits.json","private")]
        spec.write_text(json.dumps(self.spec))
        note.write_text("Figure note")
        edits.write_text(json.dumps(dict(first="Our method took 8 ms.")))
        def call(script, *args):
            return subprocess.check_output([sys.executable,"-B",SKILL/"scripts"/script,
                                            self.src,spec,*args], text=True)
        report = json.loads(call("revise.py",run,"--visual-note",note,"--edits",edits))
        self.assertFalse(report["dispatch"])
        self.assertFalse(run.exists())
        self.assertEqual(report["visual_note"],note.read_text())
        self.assertEqual(report["edits"],json.loads(edits.read_text()))
        self.assertEqual([r["role"] for r in report["recipients"] if r["stage"]=="write"],
                         ["discovery_author"])
        self.assertFalse({"scientist","skeptic","author_skeptic"} &
                         {r["role"] for r in report["recipients"]})
        call("revision_patch.py",self.out,"--local","--edits",edits)
        self.assertTrue((self.out/"manuscript/results.tex").read_text().startswith("Our method"))
        self.assertFalse(run.exists())

    def test_invalid_move_does_not_start_work(self):
        self.spec["targets"]["first"][4]="MOVE"
        for moves in ({},{"first":"first"},{"first":"wrong"}):
            with self.assertRaises(ValueError):
                revise.freeze(self.src,dict(self.spec,moves=moves))

    def test_merge(self):
        self.spec["targets"]["first"][2] = 2
        self.spec["targets"]["first"][4] = "MERGE"
        self.apply({"first":"A took 8 ms and B took 3 ms."})
        self.assertEqual(len((self.out/"manuscript/results.tex").read_text().splitlines()),2)

    def test_changed_quantity_assignment_and_reordering(self):
        self.apply({"first":"Method A took 7 ms."})
        src = self.src/"main.tex"
        dest = self.out/"manuscript/main.tex"
        def changes():
            return {s["code"] for s in checker.check(dest, src)["signals"] if s["file"]=="results.tex"}
        self.assertIn("changed_numbers",changes())
        child = dest.parent/"results.tex"
        child.write_text("Method A took 3 ms. Method B took 8 ms. Closing.")
        self.assertIn("changed_quantity_context",changes())
        child.write_text("Method B took 3 ms. Method A took 8 ms. Closing.")
        self.assertFalse(changes())
        child.unlink()
        with self.assertRaises(ValueError):
            checker.check(dest,src)

    def test_draft_assignment_and_tex(self):
        self.assertEqual(revise.proposals("@@one\n\\ref{x}",["one"]),{"one":r"\ref{x}"})
        for answer in ("@@one\n", "@@one\nX\n@@one\nY","@@two\nWrong."):
            with self.assertRaises(ValueError):
                revise.proposals(answer,["one"])


if __name__ == "__main__":
    unittest.main()
