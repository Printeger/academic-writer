# Scientific narrative regression exercises

Eleven original synthetic cases exercise whole-paper reasoning, substantive review and scope control. The mobile-navigation bundle supports a 1,500–2,200 word manuscript; the psychology case checks a different research tradition. Theory, reliability, local English editing with Chinese notes, and Chinese reconstruction of confounded development logs supply boundary cases. Version 0.4.0 adds estimation-audit, revision-followthrough and bilingual-style, using raw synthetic manuscript/implementation/evaluation materials and separate review rubrics. Version 0.5.0 adds active-edition, a paired-data revision with competing manuscript versions and changing figure approvals. Version 0.6.0 adds pulse-window, a complete short-paper revision with an 88 mm evidence figure and a version-blinded comparison. No real private manuscript or research data is included.

## Execution and independent review

Run `python tools/eval_cases.py list`. Use `python tools/eval_cases.py show mobile-navigation` to expose only the neutral task and input paths. A writer should read those files and the skill version under test. Do not give the writer [rubrics.json](rubrics.json), completed reviews, an earlier candidate's answer, or other evaluation instructions.

For an old/new comparison, use fresh independent sessions with the same raw inputs, task, model, tools, and comparable generation budget where possible. Preserve the exact skill revision and manuscript artifacts. Do not cherry-pick a candidate's best attempt. Record known environment differences. Synthetic exercises cannot establish effectiveness on an author's actual field or guarantee journal acceptance.

Only after outputs are fixed, run `python tools/eval_cases.py review mobile-navigation` in a separate review context. A human reviewer or independently run model reviewer should answer each question with `supported`, `partial`, `unsupported`, or `not_assessable`; quote a short located example and explain important omissions. State the reviewer's role and whether the reviewer was blind to version labels. Do not replace evidence with an aggregate AI score. A model review remains a model review, not independent human validation.

`check` only inventories explicit text artifacts and their hashes. For example, `python tools/eval_cases.py check mobile-navigation --artifact manuscript=/path/draft.md --artifact author_queries=/path/queries.md`. A single file can serve two roles if it contains separately labeled sections. Successful inventory does not mean the text meets the task, preserves evidence, or passes a scientific review.

## Records and schema

[cases.json](cases.json) and [schema.json](schema.json) define task IDs, raw inputs, and expected artifact roles. Independent-review questions live separately in [rubrics.json](rubrics.json). The package validator checks path integrity, schemas, duplicate IDs, and the one-to-one rubric mapping. It does not evaluate the writing.

If storing an observed comparison, record task ID, exact skill revisions, writer and reviewer identity/role, input hashes, output hashes, tool limitations, word-count method, question-by-question evidence, and unresolved findings. Keep new private manuscripts out of these public fixtures. Unexecuted cases must be labeled unexecuted. Fixes in a candidate manuscript do not count as a successful first-run behavior; report the repair separately.
