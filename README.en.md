# Academic Writer

**v0.3.0 — From scientific questions to complete manuscripts in Chinese and English.**

[中文说明](README.md) · [Design](docs/design.md) · [Scientific narrative](docs/scientific-narrative.md) · [Paper corpus](docs/corpus-sources.md) · [Validation](docs/validation.md) · [Changelog](CHANGELOG.md)

Academic Writer integrates Academic Humanizer v0.1.0 into manuscript planning, drafting, editing, translation, citation checking, figures, review and rebuttal. Natural prose is a shared requirement throughout the workflow; a paragraph edit remains a paragraph edit.

## Scientific narrative in v0.3.0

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
Tie each completed-action statement to an actual change and location.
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
- Proportional workflow: no compulsory project scaffolding for small edits; one optional context file for continuing work.
- Honest delivery: review-only stays read-only; review-and-fix proceeds; unfinished analyses never become completed claims.

Chinese and English have separate expression guides. Manuscript language stays unchanged unless translation is requested. Maverick may call this skill from its existing roles; see the [workflow contract](skills/academic-writer/references/maverick.md).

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

The repository contains exactly one installable skill, on-demand reasoning/task/language modules, five profiles, a ten-paper corpus, two optional templates, a checker, an installer and reproducible fixtures. `eval_cases.py show` exposes tasks and inputs without reading the separate review rubrics. `review` supplies reviewer questions after writing; `check` inventories artifacts and hashes without grading scientific quality. Executed runs and limitations are recorded in [validation](docs/validation.md).

Original implementation: [MIT](LICENSE). The source review distinguishes ideas adopted from upstream packages from copied material; no upstream scripts or large prompt passages are bundled. See [third-party notices](THIRD_PARTY_NOTICES.md).
