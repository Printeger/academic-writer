# Calculation summary

Synthetic exercise data only. Calculations use the supplied aggregate CSVs; they do not reproduce the simulator or verify individual episode outcomes.

## Definitions

- Per-run success percentage = 100 × successes / episodes.
- Learned-method summaries use the arithmetic mean and sample standard deviation (divisor n − 1) of four training-run percentages.
- All four runs reuse the same 60 scenarios within each family. Counts summed across runs describe 240 evaluations, not 240 independent scenarios or training replications.
- R has one evaluation per scenario and no training-run standard deviation.
- No tests, confidence intervals, bootstrap intervals, or significance thresholds were computed.

## Main results (unrounded calculations)

| Scene | Method | Runs | Evaluations | Successes | Collisions | Timeouts | Mean success (%) | Sample SD (percentage points) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| static | R | not applicable | 60 | 52 | 5 | 3 | 86.666666667 | not applicable |
| static | F | 4 | 240 | 216 | 16 | 8 | 90.000000000 | 1.3608276348795472 |
| static | T | 4 | 240 | 222 | 11 | 7 | 92.500000000 | 0.9622504486493708 |
| static | P | 4 | 240 | 226 | 8 | 6 | 94.166666667 | 0.962250448649379 |
| moving | R | not applicable | 60 | 37 | 18 | 5 | 61.666666667 | not applicable |
| moving | F | 4 | 240 | 168 | 54 | 18 | 70.000000000 | 3.042903097250921 |
| moving | T | 4 | 240 | 213 | 24 | 3 | 88.750000000 | 1.595711846260562 |
| moving | P | 4 | 240 | 225 | 10 | 5 | 93.750000000 | 1.595711846260562 |
| narrow | R | not applicable | 60 | 43 | 10 | 7 | 71.666666667 | not applicable |
| narrow | F | 4 | 240 | 182 | 34 | 24 | 75.833333333 | 2.1516574145596765 |
| narrow | T | 4 | 240 | 190 | 26 | 24 | 79.166666667 | 2.1516574145596765 |
| narrow | P | 4 | 240 | 202 | 16 | 22 | 84.166666667 | 2.1516574145596765 |

## Moving-obstacle delay results

| Delay (ms) | Runs | Evaluations | Successes | Collisions | Timeouts | Mean success (%) | Sample SD (percentage points) |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 50 | 4 | 240 | 213 | 24 | 3 | 88.750000000 | 1.595711846 |
| 120 | 4 | 240 | 194 | 38 | 8 | 80.833333333 | 2.151657415 |
| 240 | 4 | 240 | 150 | 74 | 16 | 62.500000000 | 2.151657415 |

## Differences and other checks

- T minus F mean success in static: 2.500000000 percentage points.
- T minus F mean success in moving: 18.750000000 percentage points.
- T minus F mean success in narrow: 3.333333333 percentage points.
- T mean success reduction from 50 to 120 ms: 7.916666667 percentage points.
- T mean success reduction from 50 to 240 ms: 26.250000000 percentage points.
- Main CSV: 39 rows checked. Delay CSV: 8 rows checked. Every row has 60 episodes, and the three outcome counts sum to 60.
- T main moving collisions: 24; failure annotation categories: 10 + 8 + 6 = 24.
- T 240 ms collisions: 74; annotated timing subset: 49 / 74 = 66.216216216%. The manuscript reports the original counts.
- Narrow-passage run 691: T and P each succeed in 49 / 60 evaluations; P exceeds T in the other three runs.
- Successful-episode completion-time ranges are read directly from the CSVs and are not converted to unconditional efficiency estimates.

## Architecture count query

With 146 input features (4 × 36 ranges + sine and cosine of bearing), two 128-unit hidden layers, and two output units, ordinary affine weights and biases total (146 + 1) × 128 + (128 + 1) × 128 + (128 + 1) × 2 = 35,586. The source reports 35,842 for F/T, a difference of 256. Six additional P inputs add 768 parameters, consistent with the reported P–F/T difference, but the same 256-parameter discrepancy remains. The manuscript retains the matched-architecture comparison without substituting a corrected total; an author query requests the counting convention.

## Final artifact checks

- The manuscript contains 2,116 words when counting the title, headings, table captions, and figure proposal and excluding Markdown table rows and the external exercise note (word-token rule: alphanumeric tokens with internal apostrophes or hyphens).
- All 15 numerical table rows were programmatically compared with aggregates calculated directly from the supplied CSVs, including all displayed means, sample SDs, outcome counts, and evaluation denominators.
- Required sections and figure proposal are present. Four author queries are in the separate file. No TODO, TBD, or author-query placeholder remains inside the manuscript.
- Manual source comparison covered the central F/T design, P information advantage, shared test scenes, delay protocol, failure counts, conditional times, runtime scope, and abstract–results–conclusion consistency.
- Not performed: web or publication verification, individual-episode statistical reproduction, simulation, new experiments, hardware evaluation, or actual figure rendering. The requested figure is a proposal only.
