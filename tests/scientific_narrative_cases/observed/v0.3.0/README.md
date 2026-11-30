# Observed runs — Academic Writer v0.3.0

Date: **2026-11-30**. These are model-generated outputs for original synthetic development fixtures. They are not research papers reporting actual experiments and have not undergone human expert review.

## Fixed first outputs

| Case / version | Manuscript or passage | Separate questions / next work |
|---|---|---|
| Mobile navigation, v0.2.0 | [manuscript](mobile-navigation-v0.2.0/manuscript.md) | [queries](mobile-navigation-v0.2.0/author-queries.md) |
| Mobile navigation, v0.3.0 | [manuscript](mobile-navigation-v0.3.0/manuscript.md) | [queries](mobile-navigation-v0.3.0/author-queries.md) |
| Psychology, v0.3.0 | [manuscript](psychology-null/manuscript.md) | [queries](psychology-null/author-queries.md) |
| Theory, v0.3.0 | [subsection](theory-gap/subsection.md) | [queries](theory-gap/author-queries.md) |
| Reliability, v0.3.0 | [manuscript](reliability-core/manuscript.md) | [queries](reliability-core/author-queries.md) |
| Local English edit, v0.3.0 | [passages](local-polish/revised-passages.md) | [Chinese notes](local-polish/change-notes.md) |
| Chinese results, v0.3.0 | [results](results-organization/results.md) | [proposed experiments](results-organization/proposed-experiments.md) |

Each writer received its designated skill and only the task/raw material paths for that case, in a fresh context without parent history. Writers did not receive review rubrics, another version's answer, the motivating defect diagnosis or expected conclusions. No best-of-N selection or scientific-content repair was applied to these outputs.

For GitHub portability, sandbox/source links and structured evidence paths were remapped to repository-relative locations. The scientific prose and review judgments were preserved. [run-record.json](run-record.json) retains original-output and archived-file hashes, exact input hashes, version mapping, procedure and limits. [skill-snapshots.json](skill-snapshots.json) records the tested core file hashes; the baseline's 17 distribution files were also checked against GitHub commit `809b4c86d332c484e606692bdde877deaf7fd4c3`.

## Anonymous manuscript comparison

An independent model context reviewed the two complete manuscripts without the skill, version map or repository history. Candidate X was v0.3.0; Candidate Y was v0.2.0. This mapping was not supplied until the review was complete.

The [review](blind-review/review.md) and [structured evidence](blind-review/review.json) found both manuscripts complete and consistent with the supplied numerical summaries and inferential limits. Each met the nine core rubric requirements, with minor presentation suggestions. **No overall winner was established.** The new manuscript focused the main F/T comparison and result headings more tightly; the baseline supplied a shorter query list. These observations are not evidence of general superiority or statistical equivalence.

Both writers identified a parameter-count inconsistency in the synthetic inputs and asked for clarification rather than inventing a network component. The input inconsistency remains preserved in the fixture; its discovery was not fed back to the other writer.

## Other observations and limits

The coordinating model read the other five cases against their inputs and review questions. Observed behaviors included a correctly conditional geometric proposition, retained primary-outcome uncertainty, central fault-injection evidence, a genuinely local edit, and Chinese Results that did not manufacture independent seeds or an untouched test set. This is not independent human validation.

All six v0.3.0 cases were executed once; only the full mobile-navigation case has an old/new pair. The input notes explicitly state several inferential limits, the model family was shared, and generation seeds/sampling parameters were not exposed. The collection does not establish robustness across models or arbitrary research logs. Figure outputs were proposals and captions; no rendered figure quality is claimed.

A supplied private manuscript was also reviewed read-only in a separate fresh context. Its original, data, page images and detailed review are deliberately absent from this distribution. The public regression archive contains synthetic material only.
