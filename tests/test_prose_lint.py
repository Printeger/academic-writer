"""Offline source, punctuation, provenance and exception regression tests."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

REPO = Path(__file__).resolve().parents[1]
SCRIPTS = Path(os.environ.get("ACADEMIC_WRITER_SKILL_DIR", REPO / "skills/academic-writer")) / "scripts"
sys.path.insert(0, str(SCRIPTS))
from prose_lint import scan


class ProseLintTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()

    def write(self, name, text):
        target = self.root / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
        return target

    def cli(self, path, *args):
        result = subprocess.run([sys.executable, "-B", str(SCRIPTS / "prose_lint.py"), str(path),
                                 "--json", *args], capture_output=True, timeout=8, encoding="utf-8")
        return result.returncode, json.loads(result.stdout)

    def test_tex_tree_captions_abstract_and_positions(self):
        main = self.write("main.tex", r"""\includeonly{sections/part}
% Do not follow \input{unused}
\begin{abstract}An estimate---conditioned on selection---fell.\end{abstract}
\include{sections/part}
\include{archived}
""")
        part = self.write("sections/part.tex", "\\input{figure}\n\\input{sections/figure.tex}\n")
        fig = self.write("sections/figure.tex", r"""\begin{figure}
\includegraphics[width=\linewidth]{demo_v1.0.pdf}
\caption{Fig. 1(a). 误差（在重采样后；
其他条件不变）降低。}
\end{figure}""")
        report = scan(main)
        self.assertFalse(report["errors"])
        self.assertEqual(set(report["files"]), {str(p) for p in (main, part, fig)})
        self.assertEqual(report["blocking"], 4)
        self.assertEqual([item["rule"] for item in report["findings"]],
                         ["dash", "dash", "parenthesis", "semicolon"])
        item = report["findings"][2]
        self.assertEqual((item["file"], item["line"]), (str(fig), 3))
        self.assertEqual(item["column"], item["excerpt"].index("（") + 1)
        self.assertTrue(item["handling"])

    def test_notation_citations_code_and_stats(self):
        main = self.write("main.tex", r"""Fig. 2(a), Eq.~(\ref{eq:abc}), (IoU) and (RNA).
Rates (p < 0.05; n=20) and (95\% CI [1, 2]) were reported.
(Jones et al., 2020; May, 2022) (\cite{alpha_beta}; \cite{gamma})
$\lambda_1 = f(x;y) - 2$ \(a;b\) \[x_{ab}; (b)\] $$x;y$$
\begin{align*}a &= f(x;y) \end{align*}
\begin{verbatim}\input{outside} (ignored); --- \end{verbatim}
\verb|x;y| \; \% % ignored (here); \input{absent}
Field-of-view, 0–1, 0--5, −2.5, f(x), [0,1], 图 2（b）.
Intervals [−1, 4) and (−∞, s]. As shown (Fig.~\ref{fig:label}(a)), [1;2].
""")
        code, report = self.cli(main)
        self.assertEqual(code, 0, report)
        self.assertFalse(report["findings"])

    def test_mixed_group_keeps_prose_visible(self):
        main = self.write("main.tex", r"""\caption{Recovery ($n = 15$; no control).}
Visible (95\% CI [1, 2]; provisional). 结果——初步——显著。
\begin{equation}x=\text{a; b}\end{equation}""")
        code, report = self.cli(main)
        self.assertEqual(code, 1)
        self.assertEqual([item["rule"] for item in report["findings"]],
                         ["parenthesis", "semicolon"] * 2 + ["dash", "dash", "semicolon"])

    def test_warning_signals_and_project_residue(self):
        main = self.write("text.md", "We do not claim this. 值得注意的是，参数变化很小。\n"
                                    "[paper](https://example.org/test) [@p; @q] \x60x; y\x60\n"
                                    "~~~text\n(skip); —\n~~~")
        report = scan(main)
        self.assertEqual((report["warnings"], report["blocking"]), (2, 0))
        ids = ["M2 Round 5", "v1.0-rc1", "commit d521025f", "seed 11", "sample_run", "Lane A32",
               "record.jsonl", r"run\_state", "pytest"]
        report = scan(self.write("raw.txt", " ".join(ids)))
        self.assertEqual(report["blocking"], len(ids), report)
        inline = scan(self.write("revised.md", "The build \x60v1.2.3\x60 used \x60step_num\x60."))
        self.assertEqual(inline["blocking"], 2)

    def test_math_includes_and_private_notes(self):
        entry = self.write("root.tex", r"\[x=\input{equation}\]" + "\n" + r"\input{.private/notes.tex}")
        equation = self.write("equation.tex", r"\text{unit; conditions}")
        self.write(".private/notes.tex", "unrelated; private text")
        report = scan(entry)
        self.assertEqual(report["files"], [str(entry), str(equation)])
        self.assertEqual(report["blocking"], 1)
        self.assertTrue(report["errors"])

    def test_decisions_apply_only_to_a_location_in_one_snapshot(self):
        main = self.write("draft.tex", "Quote; more; text.\n\\input{parts/a}")
        self.write("parts/a.tex", "Body")
        report = scan(main)
        first, second = report["findings"]
        decision = {"digest": report["digest"], "exceptions": {first["id"]: "Preserve quotation"}}
        accepted = scan(main, decision)
        self.assertEqual(accepted["blocking"], 1)
        self.assertIn("reason", accepted["findings"][0])
        self.assertNotIn("reason", accepted["findings"][1])
        for exceptions in ({second["id"]: " "}, {"*": "ignore"}, None, []):
            invalid = scan(main, dict(decision, exceptions=exceptions))
            self.assertTrue(invalid["errors"])
            self.assertEqual(invalid["blocking"], 2)
        decision["exceptions"][second["id"]] = "Preserve quotation"
        path = self.write("decisions.json", json.dumps(decision))
        self.assertEqual(self.cli(main, "--decisions", str(path))[0], 0)
        self.write("parts/a.tex", "Changed")
        code, stale = self.cli(main, "--decisions", str(path))
        self.assertEqual((code, stale["blocking"]), (2, 2))
        self.assertIn("stale", str(stale["errors"]))
        self.assertEqual(main.read_text(encoding="utf-8"), "Quote; more; text.\n\\input{parts/a}")

    def test_inaccessible_unsafe_or_invalid_never_looks_clean(self):
        main = self.write("draft.tex", r"""\input{missing}
\input{\dynamic}
\include{draft}
\input{../other}
\input{/etc/passwd}
\import{folder}{other}""")
        code, report = self.cli(main)
        self.assertEqual(code, 2)
        self.assertEqual(len(report["errors"]), 6, report)
        self.assertEqual(report["files"], [str(main)])
        for name, contents in (("paper.pdf", "%PDF-1.0"), ("text.txt", ""), ("body.md", "\0abc")):
            self.assertTrue(scan(self.write(name, contents))["errors"])
        if hasattr(os, "symlink"):
            draft = self.write("sub/main.tex", r"\input{outside}")
            self.write("other.tex", "sensitive; data")
            (draft.parent / "outside.tex").symlink_to(self.root / "other.tex")
            report = scan(draft)
            self.assertTrue(report["errors"])
            self.assertFalse(report["findings"])


if __name__ == "__main__":
    unittest.main()
