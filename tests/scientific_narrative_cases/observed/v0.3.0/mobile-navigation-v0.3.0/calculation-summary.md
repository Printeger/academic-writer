# Calculation summary

All inputs are synthetic. These computations reproduce descriptive summaries from the supplied aggregate records; they do not reproduce experiments.

## Inputs and estimators

- `04-main-results.csv`: 39 rows, comprising three R rows and 36 learned-policy rows.
- `05-delay-results.csv`: eight rows for T at 120 and 240 ms.
- Per-run success percentage: `100 × successes / 60`.
- Learned-method mean: arithmetic mean of the four run percentages.
- Sample SD: square root of the sum of squared deviations from the mean divided by `4 − 1`; units are percentage points.
- Outcome counts: sums across runs, with 240 evaluations of 60 shared scenarios per learned method and family; R has 60 evaluations.
- Differences: calculated from exact, unrounded mean percentages, then rounded to one decimal with decimal round-half-up.
- Completion-time ranges: minimum and maximum of the supplied run-level means over successful episodes. These are neither ranges of individual episode times nor unconditional completion-time summaries.
- No confidence intervals, hypothesis tests, significance thresholds, or fitted delay curves were computed.

## Main outcomes

Run percentages below follow the input order: 413, 587, 691, 877. These are administrative run identifiers, not evidence of paired training initialization.

| Scene | Method | Per-run success (%) | Mean ± sample SD (%) | Successes | Collisions | Timeouts | Evaluations | Range of successful-episode mean times (s) |
|---|---|---|---|---:|---:|---:|---:|---|
| Static clutter | R: Geometric reflex | 86.7 | 86.7 | 52 | 5 | 3 | 60 | 8.1–8.1 |
| Static clutter | F: Single frame | 90.0, 91.7, 88.3, 90.0 | 90.0 ± 1.4 | 216 | 16 | 8 | 240 | 7.5–7.8 |
| Static clutter | T: Temporal context | 91.7, 93.3, 91.7, 93.3 | 92.5 ± 1.0 | 222 | 11 | 7 | 240 | 7.6–7.8 |
| Static clutter | P: State informed | 93.3, 95.0, 93.3, 95.0 | 94.2 ± 1.0 | 226 | 8 | 6 | 240 | 7.2–7.4 |
| Crossing obstacles | R: Geometric reflex | 61.7 | 61.7 | 37 | 18 | 5 | 60 | 8.7–8.7 |
| Crossing obstacles | F: Single frame | 68.3, 71.7, 66.7, 73.3 | 70.0 ± 3.0 | 168 | 54 | 18 | 240 | 7.8–8.2 |
| Crossing obstacles | T: Temporal context | 86.7, 90.0, 88.3, 90.0 | 88.8 ± 1.6 | 213 | 24 | 3 | 240 | 8.1–8.4 |
| Crossing obstacles | P: State informed | 93.3, 95.0, 91.7, 95.0 | 93.8 ± 1.6 | 225 | 10 | 5 | 240 | 7.5–7.8 |
| Narrow passages | R: Geometric reflex | 71.7 | 71.7 | 43 | 10 | 7 | 60 | 9.6–9.6 |
| Narrow passages | F: Single frame | 76.7, 75.0, 78.3, 73.3 | 75.8 ± 2.2 | 182 | 34 | 24 | 240 | 8.7–9.0 |
| Narrow passages | T: Temporal context | 80.0, 78.3, 81.7, 76.7 | 79.2 ± 2.2 | 190 | 26 | 24 | 240 | 9.0–9.3 |
| Narrow passages | P: State informed | 83.3, 85.0, 81.7, 86.7 | 84.2 ± 2.2 | 202 | 16 | 22 | 240 | 8.4–8.7 |

## Temporal-policy delay outcomes

| Total delay (ms) | Per-run success (%) | Mean ± sample SD (%) | Successes | Collisions | Timeouts | Evaluations |
|---:|---|---|---:|---:|---:|---:|
| 50 | 86.7, 90.0, 88.3, 90.0 | 88.8 ± 1.6 | 213 | 24 | 3 | 240 |
| 120 | 80.0, 81.7, 78.3, 83.3 | 80.8 ± 2.2 | 194 | 38 | 8 | 240 |
| 240 | 61.7, 65.0, 60.0, 63.3 | 62.5 ± 2.2 | 150 | 74 | 16 | 240 |

## Contrasts used in the manuscript

- T minus F, crossing obstacles: 18.750000 percentage points before rounding; 18.8 displayed.
- T minus F, static clutter: 2.500000 percentage points before rounding; 2.5 displayed.
- T minus F, narrow passages: 3.333333 percentage points before rounding; 3.3 displayed.
- T success reduction from 50 to 120 ms: 7.916667 percentage points before rounding; 7.9 displayed.
- T success reduction from 50 to 240 ms: 26.250000 percentage points before rounding; 26.3 displayed.

## Reproducibility question: policy parameter totals

For a conventional fully connected network including weights and biases, the described F/T policy has:

`(146 + 1) × 128 + (128 + 1) × 128 + (128 + 1) × 2 = 35,586`.

The six additional P inputs add `6 × 128 = 768`, giving 36,354. The supplied counts (35,842 and 36,610) are each 256 larger. The same-capacity F/T comparison and 768-parameter difference are internally consistent, but the absolute totals need clarification. No input values were changed; the discrepancy is recorded in author query 1.

## Source-to-claim record

- `01-project-log.md`: candidate-selection context, test locking, exploratory six-frame pilot, and implementation-only QA records.
- `02-method-and-design.md`: task, observations, controller definitions, training, selection, common test scenes, and injected delay design.
- `03-results-and-analysis-notes.md`: outcome definitions, conditional timing, collision annotations, runtime, and documented scope limits.
- `04-main-results.csv`: all Table 1 values, main contrasts, run variation, narrow-passage tie, and conditional-time ranges.
- `05-delay-results.csv`: Table 2 rows at 120 and 240 ms and within-policy monotonic decline; the 50 ms row comes from the main CSV.
- `06-background-records.md`: synthetic conceptual context only; no bibliographic claims or external reference entries were derived from it.

## Checks actually performed

- All 47 CSV rows have 60 episodes; successes, collisions, and timeouts are nonnegative and sum to 60.
- Method/scene/run keys and delay/run keys are unique; each learned condition has the four stated runs, and R is represented once per scene family.
- Every mean, sample SD, count, and difference used in the manuscript was recomputed from the CSVs.
- Every moving-scene T success percentage exceeds every F percentage at 50 ms; each T policy declines at both larger tested delays.
- The narrow-passage tie is 49/60 for T and P in run 691; retained T narrow-passage timeouts total 24.
- The supplied collision annotations total 24 at 50 ms, matching the CSV, and the 240 ms collision count is 74. Annotations themselves were not independently reproduced.
- The manuscript was reviewed for consistency of its central claim across title, abstract, methods, results, captions, discussion, and conclusion; delay sensitivity was not presented as an equally delayed F/T comparison.
- No web search, new experiment, simulator rerun, real reference verification, or figure rendering was performed. Figure 1 is a proposal with a caption, as requested.
- All 12 main-table rows and all three delay-table rows were parsed from the delivered manuscript and matched programmatically against the recomputed estimates and outcome counts.
- The Academic Writer offline manuscript checker was run after reading its help and returned `no_signals`. This is a limited lexical check, not semantic validation, reference verification, or a publication-readiness certification.
- Manuscript word count is 2,076 whitespace-delimited words after excluding table rows and the external exercise note; title, headings, table captions, and figure proposal/caption are included. This satisfies the 1,500–2,200-word limit.
