# Resume one paper without restarting

Prefer existing records with the same information. When working in an authorized paper directory over multiple rounds, keep project records in one local `.academic-writer/` under its active root. Keep manuscript text and actual assets in the paper tree. Never write an unrelated workflow’s state, load project-provided adapters or install new orchestration. In a read-only review, do not initialize or update any files. In chat, retain the same decisions compactly without requiring files.

## Use the local helper

Use [paper.py](../scripts/paper.py) with Python 3.9+. Set `SKILL` to the installed skill directory and `PAPER` to the existing project root. This example assumes the mentioned files exist and were actually inspected.

```bash
python3 "$SKILL/scripts/paper.py" --root "$PAPER" init
python3 "$SKILL/scripts/paper.py" --root "$PAPER" status
```

Initialize once. Fill relevant Markdown notes, keeping the claim table in one place. Only the Editor writes state. Use status at the start of each round. Record a stage only after its work. Replace example paths and notes with actual ones.

```bash
python3 "$SKILL/scripts/paper.py" --root "$PAPER" record scope --note "Matched master, review copy and venue edition"
python3 "$SKILL/scripts/paper.py" --root "$PAPER" record reading --note "Compared openings and visual choices with precise locators"
python3 "$SKILL/scripts/paper.py" --root "$PAPER" record plan --track data/results.csv --note "Mapped outcomes to figures and controls"
python3 "$SKILL/scripts/paper.py" --root "$PAPER" record draft --track main.tex --track sections/results.tex --track paper.bib --note "Checked the master against source estimates"
python3 "$SKILL/scripts/paper.py" --root "$PAPER" record review --note "Rechecked changed passages and recorded open findings"
python3 "$SKILL/scripts/paper.py" --root "$PAPER" record art --note "Checked approved exports at print size"
python3 "$SKILL/scripts/paper.py" --root "$PAPER" record submission --track review.pdf --note "Inspected the anonymous target copy and outstanding declarations"
```

| Stage | Notes and dependencies |
|---|---|
| scope | PROJECT and VENUE_REQUIREMENTS. Lock active edition, actual policy or unknowns, user preferences and terminology |
| reading | After scope. [corpus.json](corpus-guide.md), WRITING_STYLE and FIGURE_STYLE. If short, add `--partial "actual access or scope reason"` and carry the gap forward |
| plan | After reading. SCIENTIFIC_POSITION, PAPER_BLUEPRINT, CLAIM_EVIDENCE_MAP, FIGURE_STORYBOARD and EXPERIMENT_PLAN. Explain a genuinely inapplicable item briefly |
| draft | After plan. Track the active manuscript, included sections and bibliography. Use separate working and submission paths when appropriate |
| art | Plan in parallel with drafting. Record after the active draft is available for print checks. [figures.json](VISUAL_DOCTRINE.md) with final source, approvals as applicable, exports and reading-size checks. Leave the array empty only for a paper with no figures |
| review | After draft. REVIEW and current figure manifest. May proceed on previews. Recheck if sources, figures or prose change |
| submission | After review and art. SUBMISSION plus tracked target copy and relevant attachments. Record actual checks, including unresolved ones. No submission is performed |

Each named note has a `.md` suffix. For each stage repeat `--track` for all additional inputs, including split sources or plots. Providing a list replaces that stage's additional list. Omitting the option retains the previous list. Paths are relative to the root, use forward slashes and avoid symlinks. For restricted external material track an authorized local provenance record and check the original separately. No automatic discovery of unlisted files. Do not put keys or unnecessary private material in notes or upload the notebook.

A new stage record increments its revision and invalidates dependent passes even if filenames stay unchanged. A tracked hash change, missing file or changed prerequisite makes the dependent record stale. Read the specific `recheck` list. Revisit affected content and refresh the record in dependency order. A fresh approval must come from the author, never from a script. The helper cannot verify reading, scientific truth, the authenticity of a decision or visual quality. `recorded` means documented. A partial reading remains visible. Do not infer submission readiness from a null next stage or a successful exit.

## Studio records

For a full project follow [studio operations](studio.md) alongside these source records. The studio validates fresh role receipts and reviewed snapshots separately. A notebook stage alone never establishes that the assigned role ran.

## Figure record example

For an older notebook, extend each record using the [current visual schema](VISUAL_DOCTRINE.md) before final checks. For each item in `figures.json` start with a stable ID and actual kind. Store only existing paths. Put planned paths in the storyboard.

```json
[{"id":"viewpoint","kind":"concept","source":"","preview":"","review":"","approval":"","approval_sha256":"","editable":"","synthetic":"none","disclosure":"","final":"","render_check":""}]
```

Use `sha256sum` or equivalent on the author-approved preview and copy its hex digest into the record. Use a versioned preview file and a decision locator per [Visualist](VISUAL_DOCTRINE.md). Record real data and source files separately from generated concepts. The final art check flags missing files, placeholder photos, absent or stale preview approval, undeclared retained illustrations and incomplete inspection records. It checks supplied entries only. Reconcile the list against every figure in the actual manuscript.
