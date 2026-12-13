# Academic Writer

**v0.8.0 · Scientific Editorial Studio**

[Coauthor readings](skills/academic-writer/references/coauthor-review.md) · [GLIO3 trial](docs/v0.8.0-trial.md) · [GLIO3 results](docs/glio3-v0.8.0-result.md)

Start with a completed draft. Seven perspectives independently read the draft before the corresponding author synthesizes their advice. Inspect native colored comments on a PDF copy or filter the offline companion by reviewer. Review alone leaves the manuscript untouched. Connect adopted IDs to edits and reread affected passages. Local polishing stays direct.

PDF markup uses PyMuPDF. Live readings use the authorized AGY CLI. Local comments and offline replay are supported.

## 0.7.4 · Revision marking

Revisions now include clean and word-level blue editions by default. For trusted LaTeX, the second PDF includes editable comments explaining each change in place. Retained words stay black.

[Revise an existing manuscript](skills/academic-writer/references/manuscript-revision.md) · [GLIO3 trial](docs/v0.7.4-trial.md) · [Results](docs/glio3-v0.7.4-result.md)

Request focused changes to a chapter or revise connected passages across the paper. Keep the original intact and inspect the new source, side-by-side comparison and patch. Apply local edits offline or commission the writing team for a substantive revision.

## 0.7.2 · Abstracts and figures

Three authors draft independently. A corresponding author helps one writer finish. Planned studies, light source checking and Codex figure production are supported.

[Writing](skills/academic-writer/references/collaborative-writing.md) · [Figures](skills/academic-writer/references/figure-production.md) · [IAP results](docs/iap-v0.7.2-result.md)

[中文说明](README.md) · [Design](docs/design.md) · [Lessons into practice](docs/usage-lessons.md) · [Scientific narrative](docs/scientific-narrative.md) · [Paper corpus](docs/corpus-sources.md) · [Validation](docs/validation.md) · [Changelog](CHANGELOG.md)

Academic Writer integrates Academic Humanizer v0.1.0 into manuscript planning, drafting, editing, translation, citation checking, figures, review and rebuttal. Natural prose is a shared requirement throughout the workflow; a paragraph edit remains a paragraph edit.

## New in v0.7.1

For an original abstract, ask three authors to frame the paper independently or give them a fixed question. The chief chooses anonymously. Scientific reviewers flag material errors and the selected role revises. Keep repositioning proposals separate from the original manuscript. Local edits and legacy projects retain their existing routes. See the [experimental guide](skills/academic-writer/references/authorship.md) and [IAP trial design](docs/v0.7.1-trial.md) · [IAP results](docs/iap-v0.7.1-result.md).

## The four loops for legacy full projects

Study real papers and choose a defensible story. Design the argument, figures and experiments together. Compose one chapter at a time, drawing on section-level exemplars. A fresh Architect reads the actual paragraph sequence before comparing it to the plan. After substantive reviews, send clean text to a new Editor medium session for literary criticism. Editor high makes the final decisions. Check both overstated and understated claims.

For a full new paper, wait for one core design decision unless the author has already confirmed the design or explicitly requested writing straight through. Art approval remains separate. Explore two distinct layouts for key concepts. See [studio operations](skills/academic-writer/references/studio.md) for the scheduler, native receipts, versioned checks and figure dependencies. For an isolated source check run `python3 skills/academic-writer/scripts/prose_lint.py main.tex --json`.

## Start with the actual task

- **Quick.** Edit a paragraph or check a specific citation directly.
- **Revision.** Find the active edition, reuse decisions and revisit dependent claims, artwork, captions and summaries when inputs change.
- **Full paper.** Check the current venue rules, then study 10–20 leading papers close to the question. Track text and actual figure inspection separately. Build a paragraph blueprint, figure storyboard and matched experiment or analysis plan before prose. Use a separate target copy when compression or anonymization could lose material.

The Editor owns Humanizer, authors the manuscript, checks for buried discoveries and overclaims, then rereads the clean copy. Editor, Scholar and Architect use Gemini high. A fresh copyedit uses medium. Visualist, Scientist and Skeptic use Codex high, with optional xhigh for difficult scientific disputes. Full and delegated revision assignments require these routes unless explicitly changed by the user. Reuse authenticated native clients and neutral execution bridges; do not start or inherit the Maverick workflow. Actual sessions, requested/reported routing and incomplete assignments are recorded separately.

Use the [role guide](skills/academic-writer/references/editorial-team.md) for routing preflight, authenticated native Codex CLI dispatch and optional, explicitly authorized text dispatch. The separate API adapter uses Gemini and OpenAI APIs with caller-selected model IDs and API keys. Missing API keys do not imply missing native CLI login. No automatic host-model substitution. For a live panel, explicitly authorize sharing reviews with the Editor. The host supplies literature access, rendering and image tools.

[Visualist](skills/academic-writer/references/VISUAL_DOCTRINE.md) places concept previews in the draft and requires author approval of the exact version before editable Draw.io reconstruction. Label synthetic photos and replace them before final use. Use only real evidence for plots. The [notebook](skills/academic-writer/references/notebook.md) tracks stages and fingerprints under the active paper’s own `.academic-writer/`. Existing project records remain usable.

[Full workflow](skills/academic-writer/references/paper-workflow.md) · [Example revision](tests/scientific_narrative_cases/observed/v0.5.0/manuscript.md) · [Chinese walkthrough](docs/workflow.md)

## Review and revision standards

Four on-demand modules connect actual manuscript lessons to drafting and revision:

- **Claim-to-evidence audit:** distinguish applicable theory/literature, implemented procedure, direct evidence and support status. Missing, uninspected and inapplicable evidence remain distinct.
- **Mathematical audit:** independently check consequential derivations, definitions, units, matrix conditions, approximations and boundary cases, then compare the actual implementation and conclusion scope. Numerical agreement does not prove a theorem.
- **Revision workflow:** prioritize findings by consequence, make supported authorized repairs, update dependent passages and record actual verification. Edited wording and a resolved scientific issue are different states.
- **Reproducibility and resources:** trace reported results to the relevant code, configuration, inputs and outputs. Assess system/resource value and actual release contents without confusing a link or unit-test pass with reproduction.

By default exclude explanatory parentheses, interrupting long dashes and semicolons from prose and captions. Honor specific author or venue overrides. Preserve mathematical/statistical notation, citations, meaningful hyphens and required formats. Compression retains decisive assumptions and evidence while respecting explicit limits. A short polish still produces a short edited passage without a full audit.

## Scientific narrative foundation from v0.3.0

Complete manuscripts and major rewrites now pass through question framing, argument design and evidence selection before drafting. The paper explains what the study establishes, why the design addresses the question, and which evidence supports the answer.

| Priority | Implemented behavior |
|---|---|
| P0 | Frame a scientific question; translate internal labels by verified role; separate manuscript evidence from project records |
| P1 | Explain method rationale; organize experiments by inferential purpose; distinguish demonstrated contributions, provisional interpretations and enabling implementation; review academic genre |
| P2 | Use a verified 10-paper exemplar corpus, five discipline/design profiles, claim-led figure planning and manuscript-level regression fixtures |

The corpus contains eight robotics and two neuroscience papers from 2017–2021, with version notes, access scope, source locators and original concise analysis. It distributes no article PDFs or copied figures. Profiles cover robotics, neuroscience, biomedical, theoretical and empirical work. Biomedical exemplar coverage is limited; the theoretical and empirical profiles are task-derived methodological guidance.

System and reliability research can legitimately center implementation evidence. The skill does not impose a theorem, a fixed seed count, a baseline quota or an alleged universal journal requirement. Observations remain observations unless the assumptions and evidence support a stronger claim.

## Install for local Codex

Requires Git access to this repository and Python 3.9+. The helper tools use only the standard library.

```bash
git clone https://github.com/Printeger/academic-writer.git
cd academic-writer
python3 tools/install.py --user
```

Default destination: `~/.agents/skills/academic-writer`. To install in an existing paper project:

```bash
python3 tools/install.py --project /absolute/path/to/paper-project
```

Use `--dry-run` to preview, or `--dest /absolute/path/to/skills` for a custom directory. To update an unmodified installation managed by this installer:

```bash
git pull --ff-only
python3 tools/install.py --user --update
```

Repeat the original `--project` or `--dest` option for those destinations. The installer protects local modifications and unmanaged installations.

Local discovery paths were checked against [OpenAI's official documentation](https://learn.chatgpt.com/docs/build-skills) on 2026-11-29. Other hosts may use their own installer. File installation is separate from model execution and tool access.

## Use one entry point

In Codex CLI/IDE, mention `$academic-writer`; in ChatGPT's skill picker, use `@` to select Academic Writer. Ordinary language is sufficient. Intent labels such as `polish` or `review` are optional, not CLI subcommands.

```text
$academic-writer
Write a complete paper from these methods, logs and results.
First establish the scientific question, supported contributions and argument.
Explain design choices and organize experiments by what they test.
Deliver the manuscript and concise author queries for missing evidence.
```

```text
$academic-writer
Polish this paragraph without changing claims, numbers, methods or citation scope.
Return the revised text and a concise change table.
```

```text
$academic-writer
Review this manuscript, make supported revisions and draft point-by-point replies.
Check applicable claims, mathematical assumptions, implementation and results.
Update the abstract, contributions, tables/captions and conclusion consistently.
Tie completed-action statements to actual changes, locations and verification.
```

```text
$academic-writer
Verify these citations: bibliographic identity, support for the exact sentence,
and whether the inference is warranted. Give source locators and access limitations.
```

## What is shared across tasks

- A scientific argument: question, design rationale, evidence, interpretation and scope.
- Scientific meaning: numbers, units, groups, uncertainty, negation, attribution and analysis status.
- Natural expression: concrete subjects/verbs, meaningful transitions and stable terminology, with no word blacklists or sentence quotas.
- Evidence discipline: no invented results, references, methods, gaps, novelty or limitations.
- Applicable support checks: theory, implementation and empirical evidence are not compulsory layers for every article type.
- Revision closure: located issues, consequence-based priority, minimal repairs and actual verification; preserve unperformed research as pending.
- Proportional workflow: no compulsory project scaffolding for small edits; reusable notes or a local notebook for continuing work.
- Honest delivery: review-only stays read-only; review-and-fix proceeds; unfinished analyses never become completed claims.

Chinese and English have separate expression guides. Manuscript language stays unchanged unless translation is requested.

Full-paper fidelity does not require reproducing every log number in the main text. Select and relocate material with provenance, while keeping selection dependence, negative findings and uncertainty that change interpretation. A wording-only edit retains substantive content.

## Tools and boundaries

```bash
python3 skills/academic-writer/scripts/manuscript_check.py revised.md --compare original.md --json
python3 tools/validate_package.py
python3 -m unittest discover -s tests -v
python3 tools/eval_cases.py list
python3 tools/eval_cases.py show mobile-navigation
```

The checker reads UTF-8 Markdown, text and TeX, never modifies inputs, and needs no network. It flags placeholders and limited token changes in numbers, units, math, citation keys and sensitive wording. Exit codes: 0 no configured signal, 1 review signals, 2 input error.

It does not validate meaning, statistics, source existence or source support. Swapping the same numbers between claims can be missed. No AI-authorship score is produced. Document editing, rendering, plotting and scholarly retrieval depend on the host's available tools; unavailable work must be reported accurately.

The repository contains exactly one installable skill, 30 on-demand reference modules, five discipline/design profiles plus one author-style profile, a ten-paper corpus, three optional templates, an installer, optional scripts and eleven synthetic task fixtures. `eval_cases.py show` exposes tasks and inputs without reading the separate review rubrics. `review` supplies reviewer questions after writing; `check` inventories artifacts and hashes without grading scientific quality. Executed runs and limitations are recorded in [validation](docs/validation.md).

Original implementation: [MIT](LICENSE). The source review distinguishes ideas adopted from upstream packages from copied material; no upstream scripts or large prompt passages are bundled. See [third-party notices](THIRD_PARTY_NOTICES.md).
