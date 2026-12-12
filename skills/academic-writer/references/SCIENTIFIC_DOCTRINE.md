# Scientific doctrine | Calibrate claims in both directions

For each central claim write two private notes. In **Positive Findings** give the strongest supported insight in plain words, a source locator and what a peer can infer or do differently. Look for an adverse result or reversal hidden by a pooled average. In **Scientific Constraints** name the smallest condition that changes that interpretation and the exact step of any overreach. A claim can be too weak in one respect and too strong in another.

Example with synthetic data. A filter halves median error among the same tracked frames but drops more frames overall. “May be useful” hides a measured gain. “Improves tracking” hides lost coverage. Lead with the gain and its population, then quantify coverage separately if supplied. Explain the mechanism as a hypothesis until the design distinguishes alternatives. Keep verification logistics in notes.

## Trace scientific claims to their actual support

Use before a full draft, a substantive manuscript review or a revision that changes central claims. Reuse an adequate existing record. For a local edit, inspect the affected claim only. Keep this working record outside clean manuscript prose unless the user requests it.

## Start with the exact assertion

Extract the central question, contribution statements, quantitative conclusions and strong words such as exact, causal, robust, complete, real-time and open-source. Record the location and the actual population, system, conditions, outcome and comparison. Split compound claims when they need different evidence.

Track consequential claims, not every sentence. The same claim in the title, abstract, contribution list and conclusion should have one record with several locations. Distinguish a claimed research gap from a demonstrated result.

## Use an applicable evidence chain

| Claim and locations | Type and scope | Theory / literature basis | Implementation / procedure | Empirical or other direct evidence | Support decision | Revision and verification |
|---|---|---|---|---|---|---|
| Exact assertion | Conditions, comparison and outcome | Assumptions, derivation or inspected source locator | Actual algorithm/procedure and version/locator | Data/result locator, analysis unit, protocol and uncertainty | Status with reason | Smallest supported change or missing check |

Include source version and a useful locator in populated cells. Distinguish author-supplied facts, inspected material, derived calculations and independently reproduced results. A source citation is not a substitute for the reasoning that connects it to the claim.

Use these decisions precisely:

- **Supported within stated scope:** the applicable, inspected evidence warrants the assertion. State what scope was checked.
- **Partially supported / overclaim:** a weaker or narrower assertion is supported; explain the missing link.
- **Contradicted:** inspected material conflicts with the assertion; identify the conflict.
- **Unresolved:** available material cannot settle the claim, including inaccessible or missing inputs. Do not call an absent attachment fabricated data or an unimplemented method.
- **Not checked:** no relevant inspection was performed. Never silently turn this into a pass.
- **Not applicable:** the evidence layer is unnecessary for this claim; give a brief reason if the omission could confuse a reviewer.

Do not average these decisions into a quality percentage. Apply only the relevant layers: a theorem may need no code or experiment, a qualitative interpretation needs source accounts and analysis rather than an algorithm, and a resource contribution needs provenance, coverage and usability. An empirical finding need not acquire a new mechanistic theory. Separate uncertainty about a claim from evidence that it is false.

## Test the link rather than the amount of evidence

| Available basis | Inference to inspect |
|---|---|
| An algebraic identity or local approximation | Does the manuscript claim new theory, global exactness or convergence? |
| A proposed algorithm or theoretical possibility | Does it claim an implemented or evaluated capability? |
| Better end-to-end system performance | Does it attribute the gain to one component without isolating it? |
| Performance after external screening | Does it claim robustness to the unscreened input or credit screening to the new method? |
| Trajectories aligned using the complete reference | Does it claim online absolute localization accuracy or conceal unavailable reference information? |
| A runtime for one module on one platform | Does it claim full-system latency, worst-case timing or unrestricted real-time operation? |
| A repository link, dependencies or scripts | Does it claim complete public implementation or successful independent reproduction? |

Read [mathematical-audit](mathematical-audit.md), [scientific-evaluation](scientific-evaluation.md), [citations](citations.md) or [reproducibility](reproducibility.md) for the relevant checks. Keep theory, implementation and evaluation versions matched. A correct formula can describe a method the code does not implement; correct code can still answer the wrong scientific question.

Check possible outcomes before interpreting magnitudes. Reconstruct a small example from the measurement rule and inspect logical invariants, such as subset relations between eligible groups. A contradiction in a summary cell warrants reconciling the counts with source records. Without those records do not diagnose individual cases or silently repair the cell. Separate results that remain identifiable from estimates that depend on the disputed entries.

## Review novelty independently

Compare each proposed contribution with the closest inspected work: what is shared, what changes, why that change matters, and what evidence tests it. Read the relevant methods and evaluations before relying on a paper for a central novelty or gap claim. An unavailable full text leaves that comparison unresolved.

Treat contribution type and support strength separately. A new method, mechanism, empirical finding, system capability, dataset, benchmark, replication or reusable research resource can be valuable. For systems and resources, examine the capability or reuse enabled, integration difficulty, evidence of utility and actual availability. Neither a new theorem nor a fixed number of innovations is required.

Do not rebrand a standard identity, routine numerical fix, descriptive label or module combination as a new theory. A combination may still contribute a tested design insight or capability; explain that basis. Test whether removing a listed contribution changes what the paper establishes or enables. Merge redundant contribution bullets without discarding valid supporting work.

## Act on the result

Correct demonstrated errors within the authorized scope. Narrow an overclaim when existing evidence supports the narrower statement. If a central result needs new data, code changes or a proof, record that need rather than invent the missing work. Preserve useful supported material and continue the task.

After changing a claim, reconcile its dependencies: title, abstract, introduction and contributions, formal statements, algorithm description, results, figures and captions, discussion, conclusion, supplement, availability statement and reviewer response as applicable. Use [revision-workflow](revision-workflow.md) to distinguish edited wording from a verified resolution.
