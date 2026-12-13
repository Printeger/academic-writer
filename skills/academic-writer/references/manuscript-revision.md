# Revising an existing paper · 0.8.1

Read the paper as its coauthor. Identify the strongest idea already in it and which passages let readers discover that idea. Retain good sentences. Show the proposed writing itself. The researcher chooses the research direction and scope. Keep scientific audits, extra experiments and referee panels out of writing assignments.

## Decide what the reader needs

- For a sentence, a local polish or a specific short repair, edit directly. Preserve the requested scope. For a complete draft or substantive review, use [coauthor review](coauthor-review.md) first. Combine adopted IDs with the edits using review_actions.py. Use [scientific review](revision-workflow.md) for explicit audits.
- For a substantive revision, start with the current edition, including figures and captions. Check for an original and later variants. Preserve any user edits. Recover prior [author decisions](project-context.md) from the latest edition. Distinguish an inferred preference from an instruction.
- Use the original title, abstract, contribution list and opening of each section to reconstruct the argument. Locate where the reader first needs an explanation, comparison or picture. Pick an explicit set of edit targets and some anchors worth preserving. For new results, follow dependencies across abstract, methods, results, captions and conclusions. Keep other sections intact. For a reviewer response also use [response guidance](review-rebuttal.md).
- With the user's authorization for the selected material and models, use [revise.py](../scripts/revise.py) for collaborative chapter or paper work. Otherwise work locally within scope and distinguish your work from a routed team. Keep the input, briefs, records and changes private. Never mix an existing project's legacy review workflow into this route.
- For a new manuscript or a commission for alternative abstracts follow [collaborative writing](collaborative-writing.md). For an existing abstract that must retain its voice and relation to the paper, include it among the revision targets.

## Prepare a scope

The host creates the JSON from the existing source and request. Use a clean source-only directory. The output copy includes its contents except build and version-control metadata. Keep credentials, private notes, scripts and unrelated files outside any distributable archive. Work in UTF-8 TeX, Markdown or text. Extract readable source first for PDFs. Word redlines require document-aware tools.

~~~json
{
  "goal": "Connect the opening to the method. Keep the derivation.",
  "decisions": ["Use the authors' existing name for the estimator."],
  "read": {"main.tex": [14, 29], "intro.tex": [], "method.tex": []},
  "targets": {
    "opening": ["intro.tex", 3, 11, "narrative_author", "REWRITE"],
    "method": ["method.tex", 4, 8, "invention_author", "REFINE"],
    "proof": ["method.tex", 10, 25, "invention_author", "KEEP"]
  }
}
~~~

Use project-relative paths. Ranges are inclusive, one-based original lines. Empty read ranges mean entire files. Only listed context goes to the writing team, along with the request, decisions, selected images through the separate visual route and any supplied notes. Read every relevant section for a full-paper job. Exclude biographical and unrelated material. Use meaningful IDs with Latin letters, digits, underscores or hyphens starting with a letter. Never overlap target ranges. Include complete sentences and intact LaTeX commands.

| Action | Meaning |
|---|---|
| KEEP | Preserve the entire range. Untargeted areas also remain as written |
| REFINE | Improve expression and keep substantive detail |
| REWRITE | Rebuild the argument around selected evidence |
| MERGE | Recompose contiguous passages as one unit |
| MOVE | Move the original range before a KEEP anchor. Add e.g. `"moves":{"result":"anchor"}` to the scope |
| INSERT | Supply a one-line anchor. Write new text immediately before it |

The host sets the editable bounds. The corresponding author chooses the through-line and can recommend leaving an assigned passage alone. Apply that decision with the original text in the final edits. Preserve deliberate exceptions to style. Use a fresh scope for any expanded authorization.

## Writing and handoff

Run from the skill directory. Prepare reasons.json before the final command following the delivery instructions below. The examples assume inspected TeX. Omit --trusted-tex for other sources. ROOT is the source directory, SCOPE is the JSON file, RUN is a fresh private directory outside ROOT, OUT is a new destination outside both. The first command only previews the material. Omit the final two flags of the second command to continue through handoff in one call.

~~~sh
python3 scripts/revise.py "$ROOT" "$SCOPE" "$RUN"
python3 scripts/revise.py "$ROOT" "$SCOPE" "$RUN" --authorized --until write
python3 scripts/revise.py "$ROOT" "$SCOPE" "$RUN" --authorized
python3 scripts/revise.py "$ROOT" "$SCOPE" "$RUN" --replay
python3 scripts/revision_patch.py "$ROOT" "$SCOPE" "$RUN" "$OUT" --reasons reasons.json --trusted-tex
~~~

For offline coauthor preparation, the preview lists supplied text, local edits, figure notes and recipients by stage. Review it **with** the same --visual-note and --edits arguments planned for live calls. Future model responses are unknown. For a complete set of locally written edits, skip the model stages and run the following directly. The edits JSON maps every REFINE, REWRITE, MERGE and INSERT ID to the complete replacement text. This creates no model records.

~~~sh
python3 scripts/revision_patch.py "$ROOT" "$SCOPE" "$OUT" --local --edits local.json --reasons reasons.json --trusted-tex
~~~

1. The steward (Neon high) reads first. The creative director (Neon xhigh), discovery, invention and narrative writers then propose concrete alternatives independently. Stop at read or ideas to inspect these stages. Use the [Visualist](figure-production.md) on actual pages for figure-linked work. Give the planner and authors a concise text interpretation via --visual-note FILE from the plan stage onward. Keep the file identical for replay. Commission new artwork only when useful and in scope.
2. The corresponding author (Neon xhigh) gives editorial direction in plan.json. The narrative author (Neon medium) owns the opening, invention author (Hydrogen high) explains technical design, discovery author (Neon high) interprets evidence. Assign by purpose. Only writers with prose targets draft. Each receives the source, steward memo and shared plan. Inspect drafts.json for local corrections. With --edits FILE on revise.py pass a JSON object of target IDs to replacement strings before the two final readings. Use the same arguments for replay.
3. Read handoff.json. The corresponding author follows transitions and terminology with the plan, original targets, four lines of surrounding context on each side and the revisions. The source Scholar receives the full declared reading range and checks for factual and attribution changes in supplied material. Confirm uncertain sources separately. Neither has veto power. Incorporate suitable repairs through --edits FILE on revision_patch.py. This second file contains final local changes after the two readings. Report which changes were made locally. Do not represent handoff feedback as a check of later edits.
4. Inspect comparison.html, changes.patch and changes.json. Check numbers against original groups, comparisons, units, denominators and conditions. Use manuscript_check.py on the new entry with --compare against the original entry for a recursive literal TeX comparison. A signal asks for reading in context. No signal cannot prove fidelity. Inspect both builds and their final logs. Check pages, citations, formulae and figures before delivery. The patcher preserves structural tokens and inline math during ordinary rewrites. Deliberate equation changes need separate, explicit editing and verification.
5. For the next round, use the chosen working copy and carry forward only accepted decisions. Refresh affected targets. Replay is offline for unchanged records. An authorized restart of an interrupted run reuses completed calls. Verify no process remains before moving any abandoned lock out of active. A new source, instruction or model assignment requires a fresh run. Never edit old receipts.

Deliver the revised paper first, with original and changed passages easy to compare. Mention factual questions only where the materials leave a concrete ambiguity.

## Deliver both editions by default

Apply this to local edits and team revisions of an existing paper, including a single edited passage in a supplied project. Keep the original intact. The host writes the reasons **after** deciding the actual final wording, without another writing call or asking the researcher to supply explanations. Use the user's language. Each paragraph should say what was unclear or missing, what changed and how that helps the reader. Ground it in the actual before and after text. Never attribute an inferred motive to the researcher. Keep review notes out of the clean manuscript.

Map changed target IDs to explanations in a private UTF-8 reasons.json. Give each independent editorial decision its own reason. Group all blue runs for that decision. For multiple decisions in a target, the first begins at the start. Each subsequent `at` is a unique exact prefix in the final replacement, in order, outside commands and intact words. Prefer sentence boundaries. For example, for a revision whose second part starts with “On the bridge” use the following.

~~~json
{
  "opening": [
    {"at":"","why":"开头先写卫星信号反射如何影响局部运动估计，让读者在看到两层架构前理解分层的目的。"},
    {"at":"On the bridge","why":"桥面上缺少前向几何约束，却能接收卫星速度。把两种条件放在同一句，解释为何此时要恢复反馈。"}
  ],
  "method": "把符号定义移到公式前，读者第一次看到状态向量时就能区分位姿与偏置。"
}
~~~

- For inspected, trusted TeX, **include --trusted-tex by default** in the final command above. Use latexmk, the manuscript's TeX packages including xcolor, and a Python environment with PyMuPDF (tested with 1.25.5, install into an isolated environment if needed). Select --entry paper.tex for an ambiguous root and --engine xelatex or lualatex as required. The helper disables shell escape and project latexmk configuration. It is not a sandbox. Never compile untrusted sources. Previews and untrusted inputs omit --trusted-tex.
- Deliver clean.pdf and review.pdf together. Only replaced and inserted words turn blue. Retained words, moved phrases, intact formulas and references retain their formatting. For a deletion or a move, anchor the note to surviving text and explain what was removed or relocated. Check repeated words, hyphenation, opaque macros, relocated phrases and Chinese character boundaries manually. Avoid recoloring a whole paragraph for convenience.
- The locator build finds the typeset positions, including floats. The PDF contains editable native Underline comments with multiple text ranges per reason, repeated on each affected page. Open the comments pane to read them. Check annotations.json against review.json and inspect actual PDF pages. A regular TeX rebuild of marked/ provides colors alone. To recreate comments, copy manuscript/, marked/ and review.json to a fresh directory and run `python3 scripts/review_pdf.py NEW_DIR --trusted-tex`.
- For Markdown or plain text supply the clean source and review.html with inline reasons. For TeX without a working build, supply the available source editions and HTML excerpts, report the specific issue and keep the PDF task open. A missing reason, unmapped note or text mismatch must be repaired before calling the PDF complete. Keep any clean.pdf or unannotated.pdf as partial artifacts, correct the affected input and rerun the final command into a fresh directory. Reuse valid model receipts. Never invent filler reasons.
- On an explicit clean-only request pass --clean-only and omit --reasons. Read-only reviews stay read-only. For a pasted passage without a project give the clean passage and a marked comparison with reasons in a suitable format. Use the clean copy as the next baseline when accepted. Never layer markup over an earlier review copy.
