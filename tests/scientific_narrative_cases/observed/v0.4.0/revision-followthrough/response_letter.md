# Response to the reviewer

The revision uses only the supplied synthetic study record, manuscript, and result summaries. We have corrected the coverage-dependent comparison, narrowed the component and covariance claims, separated front-end timing from deployment performance, and compressed the manuscript. Section and paragraph references below identify the Markdown revision because final page and line numbers are unavailable. No algorithms or input data were changed, and no new research experiments were run.

## Comment 1: Incomplete trajectories and sequence-wise improvement

> The fourth sequence appears shorter for the full system. Please clarify how failed or incomplete trajectories enter the aggregate and whether improvement holds on every sequence.

**Response.** The full system's sequence D ends at 35% of the reference timestamps. Its reported 0.10 m RMSE describes that prefix, whereas registration's 0.15 m describes the complete sequence. The original means, 0.1725 m for registration and 0.1600 m for the full system, were arithmetically correct averages of the four available entries, but their coverage differed. We have withdrawn the resulting 7.2% improvement claim and the statement that all four trajectories completed.

We recalculated an unweighted mean of the supplied sequence RMSEs over the three jointly complete sequences:

$$
\overline{r}_{\mathrm{registration},A:C}=(0.17+0.16+0.21)/3=0.1800\ \mathrm{m},
$$

$$
\overline{r}_{\mathrm{full},A:C}=(0.12+0.15+0.27)/3=0.1800\ \mathrm{m}.
$$

These are descriptive means of sequence RMSEs, not pooled timestamp-level RMSEs or evidence of equivalence. The full system improves A by 0.05 m and B by 0.01 m, but worsens C by 0.06 m. No full-trajectory improvement can be inferred for D. The missing 65% has no paired full-system observations, and raw poses are unavailable for a matched-prefix recalculation.

The revised aggregate excludes D for both methods without imputing its missing outcome. Table 1 still displays D and its coverage, while Results reports completion as 3/4 for the full system and 4/4 for registration. The A–C comparison is explicitly conditional on joint completion, so incomplete performance remains visible rather than disappearing from the evaluation. Methods now defines the metric as trajectory disagreement after rigid alignment without scale fitting, rather than unaligned online position error.

**Locations:** Abstract; Section 2, final paragraph; Section 3, first paragraph; Table 1 and its caption; Fig. 2 caption; Sections 4–5.

**Status:** Reporting and arithmetic corrections completed and checked against `results.csv` and the study record. A comparable four-sequence full-trajectory mean and a matched D-prefix comparison remain unavailable.

## Comment 2: Evidence for retention alone

> Retention, weighting, and initialization change together. Please establish which evidence supports the retention component itself. I recommend a matched retention-only comparison.

**Response.** The supplied runs do not isolate retention: weighting and initialization change at the same time. We have removed claims that retention independently improves accuracy or that additional experiments already establish its contribution. The Introduction now identifies the comparison as an evaluation of the complete configuration, and the Abstract, Discussion, and Conclusion preserve the unresolved component attribution.

The local elimination argument establishes a property of the fixed quadratic model, not an empirical accuracy benefit from retention alone. A matched retention-only comparison is appropriate for estimating that separate contribution. The author has drafted a configuration but has not executed it. A future comparison would need to hold weighting, initialization, inputs, and evaluation fixed while changing retention. That is a proposed comparison and supplies no result in this revision. No algorithm or data changes or new runs were authorized or performed.

**Locations:** Abstract, final sentence; Section 1, final sentence; Section 2, local-model interpretation; Section 4, third sentence; Section 5.

**Status:** Unsupported attribution and false completed-experiment statements corrected. The requested matched experiment remains pending and has not been treated as resolved by narrower wording.

## Comment 3: Assumptions and the scope of exact covariance

> State the assumptions needed for Eqs. (1) and (2), and explain what covariance is exact. The current abstract seems broader than the mathematical argument.

**Response.** Section 2 now keeps the essential conditions with Eqs. (1)–(2): a fixed linearization point, a symmetric normal matrix, a fixed gauge, positive-definite $H$ and $H_{aa}$, and residual weights fixed throughout the reduced solve. These conditions hold for the local model reported in the study record. Positive definiteness of $H$ also makes its Schur complement $S$ positive definite and invertible.

We checked the block-elimination algebra. The lower normal equation gives

$$
a=H_{aa}^{-1}(b_a-H_{ax}x).
$$

Substitution into $H_{xx}x+H_{xa}a=b_x$ gives $Sx=b_x-H_{xa}H_{aa}^{-1}b_a$, preserving the subtraction in Eq. (1) and yielding Eq. (2). The equation numbers and mathematical operations are unchanged.

For the Gaussian model whose precision is $H$, block inversion gives the retained marginal covariance $(H^{-1})_{xx}=S^{-1}$. This covariance is exact for that fixed, gauge-fixed local Gaussian model. It is not a global covariance result for the nonlinear estimator. Relinearization and possible weight updates between iterations make the expression a local approximation for that estimator. We removed the global consistency claim and explicitly state that global consistency and convergence are not guaranteed by this argument.

The supplied study record reports that the implementation uses Eq. (1)'s subtraction, but no source code is provided. Our verification covers the algebra and the documented assumptions, not an independent inspection or execution of the implementation.

**Locations:** Abstract, covariance sentence; Section 2, conditions around Eqs. (1)–(2) and the covariance paragraph; Section 5, removal of the global guarantee.

**Status:** Mathematical exposition and dependent overclaims corrected; the stated block algebra was checked. Nonlinear global guarantees and implementation correspondence were not independently established.

## Comment 4: Timing and deployment evidence

> Please distinguish front-end processing time from end-to-end timing. A real-robot trial would be useful if deployment is claimed.

**Response.** The saved timer measures only the front-end update on a desktop CPU, with a mean of 18 ms over the recorded input. It excludes background optimization, sensor acquisition, queuing, and output publication. We have retained the observed 18 ms mean with those boundaries and removed the claims of a sustained 55 Hz complete-system rate and 55 Hz end-to-end performance. Taking the reciprocal of a mean module-processing time does not establish either claim.

Methods identifies the front end and separate background optimizer. Results now reports the timer's actual scope. Discussion states that end-to-end latency, sustained throughput, deadline misses, and real-robot performance have not been evaluated. No latency distribution, throughput measurement, deadline-miss rate, or robot trial is available. The discussed robot trial has not been scheduled or performed. Deployment reliability therefore remains unresolved in the Conclusion.

**Locations:** Section 2, final sentence; Section 3, second paragraph; Section 4, final sentence; Section 5. Unsupported real-time statements were also removed from the Abstract and Introduction.

**Status:** Timing terminology and deployment claims corrected. End-to-end timing and robot validation remain unperformed research work.

## Comment 5: Repetition and length

> The results and discussion repeat several claims. Please reduce repetition while retaining the necessary methodological conditions.

**Response.** Results now presents the coverage-aware descriptive comparison and the measured front-end time. Discussion addresses inference limits and missing comparisons without repeating the numerical results. The Abstract summarizes the bounded finding, and the Conclusion states its remaining scope. We retained all original section headings and equation numbers, together with the fixed-model assumptions, alignment procedure, one-run design, completion denominator, and unfavorable C result.

The final length was checked after excluding headings, display equations, table content, and captions. Sections 1–5 contain 357 words. Including the 52-word Abstract gives 409 words, so both conventions satisfy the requested 350–450-word range. Counting uses whitespace-separated words, with inline mathematical expressions counted as words. The counts are also recorded in `revision_record.md`.

**Locations:** All manuscript sections, especially Sections 3–5.

**Status:** Compression completed. Numerical claims, qualifications, cross-references, and all completed-action statements in this response were checked against the delivered Markdown revision. The supplied material contains no figure artwork or complete typeset file, so the Fig. 2 caption was revised without claiming that a graphic was redrawn or visually verified.
