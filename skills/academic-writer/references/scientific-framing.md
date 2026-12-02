# From a project to a research question

Use before a complete manuscript, multi-section draft or major narrative rewrite. The purpose is to find the argument the evidence can sustain, not to make the work sound more important.

## Identify the kind of knowledge

Choose the article's actual contribution: a method, empirical relationship, mechanistic explanation, theoretical result, dataset/resource, system, replication, negative finding, qualitative interpretation, or a combination. An implementation can be a scholarly contribution when it establishes a new capability or a transferable design insight through suitable evidence. A descriptive study need not pretend to prove a mechanism.

Separate three questions:

- **Practical need:** What task or difficulty matters to users or researchers?
- **Research question:** What is not yet established about the phenomenon, method or conditions?
- **Study answer:** What do these observations, analyses or proofs actually establish?

A team finishing a release answers an operational question. A paper needs an answer relevant beyond that release, even when the evidence concerns a specific system or setting. General relevance does not require an unconditional universal law.

## Make a compact argument brief

Infer from supplied material, or reuse the existing brief. Keep it internal unless the user asks for a plan or the project needs continuity.

| Item | Write |
|---|---|
| Question | A specific relationship, capability, explanation or boundary to investigate |
| Proposed answer | One sentence whose scope matches the available evidence |
| Basis | Which data, comparison, analysis, source passage or proof supports it |
| Alternative | A plausible competing interpretation that the study does or does not distinguish |
| Contribution status | Demonstrated finding; provisional interpretation; enabling implementation |
| Audience relevance | What a reader can now understand, test, use or reconsider |
| Boundary | Conditions outside the evidence and the largest remaining inferential gap |

Do not fill unknown cells with invented facts. An unsupported hypothesis is a useful framing option, not a result. Continue drafting supported sections and place exact missing-evidence questions outside the manuscript.

## Classify contributions by evidential status

1. **Demonstrated contribution:** Supported method behavior, empirical finding, proved result, validated resource or well-evidenced interpretation. State what changed in knowledge and under what conditions.
2. **Provisional interpretation:** A plausible mechanism, extrapolation or proposed protocol whose evidential requirements are not yet met. Use its appropriate status and identify the discriminating evidence.
3. **Enabling implementation:** Infrastructure or engineering work required to obtain results. Include scientifically consequential details; do not count routine tooling as independent novelty.

These are working labels, not a prestige hierarchy or manuscript headings. Contribution type and evidence strength are separate. A bounded empirical result may be stronger than an unsupported theoretical claim.

No fixed number of contributions is required. Do not divide one contribution into three by calling its implementation, test and deployment separate innovations. A missing citation does not establish an unexplored literature gap.

Assess novelty separately from developer descriptions using [claim-evidence-audit](claim-evidence-audit.md). Compare the closest inspected work, the actual difference, its scientific or reusable value and the evidence for that difference. Standard mathematical identities and routine numerical repairs are not new theories. A well-evaluated system or genuinely usable resource can be a primary contribution without a new theorem; inspect its capability, utility and actual availability with [reproducibility](reproducibility.md).

## Change the narrative object

Synthetic engineering note:

> Build R7 passed export checks. Variant S2 increased the success rate and is ready for deployment.

Scientific direction, only if supported:

> We examine whether the additional temporal cue improves collision avoidance when geometric observations are ambiguous. The comparison isolates the cue's contribution; deployment checks establish implementation consistency.

This is a change in the question and evidence structure, not a prescribed sentence. If the comparison changes several factors, it does not isolate the cue. Do not repair that design by writing “ablation.”

Chinese distinction:

> “完成了算法、部署和测试”记录工作量；“在何种条件下，这种观测足以支持控制，以及何时失效”提出可研究的问题。

Use the second framing only when the actual study investigates those conditions. Do not import a stronger paper into weaker evidence.

## Before drafting

Can the author state the question without a release ID? Is the answer more than “the pipeline runs”? Would the central evidence persuade a researcher unfamiliar with the team's history? Is the proposed contribution supported, and is its novelty independently established or still to be checked?

Resolve what the materials allow, then write. This step is not an outline-approval gate.
