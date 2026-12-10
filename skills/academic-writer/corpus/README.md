# Narrative corpus / 学术叙事语料索引

[manifest.json](manifest.json) contains bibliographic records and original analytical notes for **10 real papers**: eight robotics examples and two neuroscience examples, with journal publication years from 2017 to 2021. It is a small, purposive teaching collection. It is not a representative sample, a citation recommendation list, a journal ranking, or proof that a text was written without AI.

The material teaches choices about questions, methods, comparisons, figures and scope. It does not supply text to paraphrase into a new manuscript. A published article can be useful for one narrative move and still contain unsupported rhetoric or evaluation limitations.

## Use the collection

1. Identify the manuscript's discipline, study design and the editorial decision being made.
2. For background leads in the [per-paper study](../references/corpus-guide.md), select matching records using `domain`, `paper_type` and `retrieval_tags`. Read their `version_note`, `inspection_note` and `limits` before their analytical notes.
3. Inspect the indicated original sections if the decision needs more detail. Verify the current destination and access rights; an earlier successful read does not guarantee future availability.
4. Transfer a rhetorical function, such as connecting a control to a rival explanation, to the user's evidence. Do not import the source paper's findings, novelty claim, numbers or technical assumptions.
5. Record which examples informed the choice. If relevant full text cannot be read, say so; use `abstract_only`, `metadata_only` or `partial_full_text` rather than inventing a detailed analysis.

Useful matches include:

| Editorial need | IDs |
| --- | --- |
| Explain a system or software contribution | `vinsmono2018`, `orbslam2_2017`, `brainspace2020` |
| Connect a formal model to a test | `latency2019`, `cpcflight2021`, `softsim2020` |
| Separate performance, mechanism and transfer | `egoplanner2021`, `agileflight2021` |
| Explain measurement coverage | `robotcar2017`, `brainspace2020` |
| Organize rival explanations and observation windows | `reinhart2019` |

For example, retrieve selected records locally without a new dependency:

```python
import json
from pathlib import Path

corpus = json.loads(Path("corpus/manifest.json").read_text(encoding="utf-8"))
selected = {"latency2019", "egoplanner2021"}
for record in corpus["records"]:
    if record["id"] in selected:
        print(json.dumps(record, ensure_ascii=False, indent=2))
```

## Meaning of the fields

- `year` is the journal publication/issue year. For RobotCar, online publication was 2016 and the issue was 2017; EGO-Planner appeared online in 2020 and in the 2021 issue.
- `doi` and `publisher_url` identify the journal article. They do not imply that the journal's version of record was the version read.
- `fulltext_url` identifies the actual readable paper/author manuscript. `version_note` records the distinction. In particular, the VINS-Mono record analyzes the 2017 arXiv preprint associated with the 2018 article.
- `access_scope: full_text` means the body was accessible and the recorded sections were inspected. It does not mean every proof, supplement, dataset, video or code path was audited. `inspection_note` and `source_locations` specify the real scope.
- `source_locations` names exact sections and figure/table identifiers, with PDF page numbers or official figure URLs. PDF page numbers count from one, including cover pages. Figure numbers can differ across versions.
- `narrative_moves`, `figure_moves`, `transferable_lessons` and `limits` are original editorial interpretations, not author quotations or journal policies.
- `metadata_sources` records primary publisher, author or institutional sources used to verify the record. `retrieval_tags` are indexing choices, not bibliographic keywords claimed by the authors.

All ten records had body-text inspection and at least one actual figure image inspected on **2026-11-30**. Seven robotics PDFs were read from public author/publisher copies and rendered temporarily; the Nature Communications example was read as publisher HTML with official figure images. The neuroscience records were prepared from PMC full text, with actual publisher figure images inspected. The corpus does not package those source files.

## Copyright and maintenance

Only metadata, source links and short original analyses belong in this folder. Do not commit publisher PDFs, article XML/HTML dumps, figures, or long excerpts merely because a URL is public. This collection deliberately avoids redistribution even when a source has a permissive open-access license.

To add a paper, verify its metadata against a primary source, identify the exact version actually read, inspect its argument and a relevant figure, and write a short critical note. Keep analysis focused on one or two transferable decisions. Preserve a record of access limitations and distinguish reported empirical results from your interpretation. Do not fill venue quotas with fabricated papers, abstracts labeled as full text, or irrelevant style claims.

For submission requirements, consult the journal's current official guidance separately. This collection supports [robotics](../profiles/robotics.md) and [neuroscience](../profiles/neuroscience.md) profiles; it does not override the user's discipline, target article type or supplied evidence.
