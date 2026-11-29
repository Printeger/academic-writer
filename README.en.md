# Academic Writer

**v0.2.0 — One skill for evidence-grounded academic writing in Chinese and English.**

[中文说明](README.md) · [Design](docs/design.md) · [Sources](docs/source-review.md) · [Validation](docs/validation.md)

Academic Writer integrates Academic Humanizer v0.1.0 into manuscript planning, drafting, editing, translation, citation checking, figures, review and rebuttal. Natural prose is a shared requirement throughout the workflow; a paragraph edit remains a paragraph edit.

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
Draft Results and Discussion from these supplied outputs.
Keep planned analyses separate from completed results.
Use clear academic English and list missing evidence outside the manuscript.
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

- Scientific meaning: numbers, units, groups, uncertainty, negation, attribution and analysis status.
- Natural expression: concrete subjects/verbs, meaningful transitions and stable terminology, with no word blacklists or sentence quotas.
- Evidence discipline: no invented results, references, methods, gaps, novelty or limitations.
- Proportional workflow: no compulsory project scaffolding for small edits; one optional context file for continuing work.
- Honest delivery: review-only stays read-only; review-and-fix proceeds; unfinished analyses never become completed claims.

Chinese and English have separate expression guides. Manuscript language stays unchanged unless translation is requested. Maverick may call this skill from its existing roles; see the [workflow contract](skills/academic-writer/references/maverick.md).

## Tools and boundaries

```bash
python3 skills/academic-writer/scripts/manuscript_check.py revised.md --compare original.md --json
python3 tools/validate_package.py
python3 -m unittest discover -s tests -v
```

The checker reads UTF-8 Markdown, text and TeX, never modifies inputs, and needs no network. It flags placeholders and limited token changes in numbers, units, math, citation keys and sensitive wording. Exit codes: 0 no configured signal, 1 review signals, 2 input error.

It does not validate meaning, statistics, source existence or source support. Swapping the same numbers between claims can be missed. No AI-authorship score is produced. Document editing, rendering, plotting and scholarly retrieval depend on the host's available tools; unavailable work must be reported accurately.

The repository contains exactly one installable skill, 12 on-demand reference modules, two optional templates, a checker, a safe installer and reproducible tests. Behavioral cases are synthetic and limited; see [validation](docs/validation.md).

Original implementation: [MIT](LICENSE). The source review distinguishes ideas adopted from upstream packages from copied material; no upstream scripts or large prompt passages are bundled. See [third-party notices](THIRD_PARTY_NOTICES.md).
