# Review whether the draft functions as a research paper

Run after a complete draft or substantial narrative rewrite. This is a reasoned manuscript review, not an AI-authorship detector or a keyword score.

## Read across the whole argument

| Question | Evidence to inspect | Effective repair |
|---|---|---|
| Does the paper investigate a scientific question? | Title, abstract, introduction, conclusion | State the supported question and answer; remove release-acceptance framing |
| Are contributions differentiated? | Contribution statements and corresponding evidence | Separate demonstrated findings, provisional interpretations and enabling work |
| Does the method have a rationale? | Design explanation, equations, assumptions and component tests | Explain why necessary choices address the difficulty; flag missing evidence |
| Do results answer distinct questions? | Section order, controls, denominators and negative findings | Organize by comparison purpose rather than chronology |
| Is interpretation warranted? | Mechanisms, theorem statements, generality and causal verbs | Supply explicit assumptions/proof or calibrate to observed evidence |
| Does the reader see the strongest supported result? | Compare the clearest result or proof with the lead claim, title and key figure | Restore a buried insight or trade-off. Remove unnecessary apologies without upgrading causal or novelty claims |
| Can outsiders read the paper? | Internal IDs, unexplained labels and terminology | Use meaningful concepts with a traceable mapping |
| Is engineering detail proportionate? | Main-text space and role of QA/build records | Retain scientific information; relocate routine operational records |
| Do figures advance the argument? | Figure order, captions and text references | Give each figure a clear comparison or reasoning job |
| Is the prose scholarly and natural? | Paragraph purpose, transitions and terminology | Remove empty abstractions, defensive padding and templated rhetoric |
| Are claims consistent across sections? | Abstract/results/discussion/conclusion/captions | Reconcile scope, uncertainty, comparisons and contribution status |

For a substantive audit, use [claim-evidence-audit](claim-evidence-audit.md) to distinguish theory, implementation and direct evidence. Check consequential formulas with [mathematical-audit](mathematical-audit.md). A natural narrative can still conceal an invalid derivation or a capability absent from the evaluated implementation.

Read the title, abstract, main figure captions and conclusion as a busy colleague would. State what changed relative to the closest relevant comparison and why it matters, where applicable. Then check the body. If this reading sells the result short or promises too much, locate the mismatch. Treat either direction as a real editorial issue. Send the Editor the supporting passage and the smallest correction needed. Leave speculative objections in the review.

## Catch failures that surface editing misses

- Workload presented as contribution: “we completed development, deployment and tests.”
- A list of modules presented as a method explanation.
- A chronological list of results with no reason for the next comparison.
- Equation decoration: symbols whose assumptions or role are never explained.
- Raw measurements or a failure timeline presented as a mechanism without testing alternatives.
- “No leakage,” “safe,” “optimal,” “general” or “the first” beyond the evidence.
- An abstract that inventories all experiments instead of communicating the answer.
- A discussion that repeats numbers or advertises applications without interpreting results.
- Long disclaimers that obscure a precise, bounded positive finding.
- Impressive-sounding nouns replacing concrete reasoning in either language.

No isolated word proves a genre problem. “Release,” “test,” versions and fault injection may be essential in a software/reliability research paper. Judge their function relative to the claim.

## Review and act at the authorized depth

For review-only tasks, report:

**Location → observed feature → why it affects scientific interpretation → evidence needed or smallest revision.**

For a continuing or full review, add severity, verification method and actual status using [revision-workflow](revision-workflow.md). Do not call an issue closed because a paragraph was rewritten. Keep scientific gaps separate from optional style preferences.

For review-and-rewrite tasks, fix supported problems, preserve unresolved scientific gaps, and deliver the revised paper. Do not fabricate an external comparison, theorem, real-world experiment or mechanism to satisfy the review.

Do not require new experiments for every weak sentence. Separate expression problems, evidence-organization problems and research-design gaps. The first two can often be fixed now; the third must remain visible.

Give a small number of consequential findings, not a generic checklist or arbitrary numerical “academic score.” A draft can read as a paper while still lacking evidence for its most ambitious claim.
