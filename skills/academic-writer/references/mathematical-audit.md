# Audit mathematics and the implemented method

Use for substantive review of equations, proofs, estimators, optimization or algorithmic claims. Match the audit to the actual method; do not require a mathematical model for a qualitative argument or run this workflow for punctuation editing. Check correctness independently before making the exposition more persuasive.

## Establish the audit scope

Identify the manuscript version, core mathematical claims, their dependent equations and available code/configuration. Read the problem definition before checking an isolated formula. Distinguish a supplied derivation from one independently checked and a code inspection from an executed comparison.

For a requested complete mathematical audit, inventory all core equations and formal claims. Record which were checked, which remain unresolved or uninspected, and why. For a local request, inspect its necessary dependencies and report that limited coverage. Missing code prevents an implementation check; it does not by itself demonstrate an implementation error.

## Re-derive before comparing

Write down the definitions and assumptions, then independently derive the consequential step rather than repeat the manuscript's explanation. Use the following checks where applicable.

| Layer | Inspect |
|---|---|
| Definitions | State/input/output, domains, coordinate frames, time indices, perturbation convention, overloaded symbols and all quantified variables |
| Dimensions and units | Vector/matrix/Jacobian shapes, conformable products, physical units, residual scaling and weighting; matching shapes alone do not establish matching meanings |
| Algebra and calculus | Signs, factors, transposes, multiplication order, gradients, Hessians and Jacobians against the stated objective and residual convention |
| Probability | Conditioning, dependence, noise distribution, covariance, expectations and which uncertainty is represented or omitted |
| Matrix conditions | Symmetry, rank, definiteness, null spaces and conditions for an inverse or factorization; do not silently replace an inverse with a pseudoinverse or add regularization |
| Approximation | Exact identity versus linearization, retained/discarded terms, expansion point, error order, validity range and whether later updates preserve the claimed relation |
| Proof logic | Assumptions, quantifiers, implication direction, existence/uniqueness, local/global scope and every consequential step supporting the stated conclusion |
| Boundary cases | Zero information, singular/degenerate cases, limiting parameters, inadmissible inputs and counterexamples within the claimed domain |

Use symbolic manipulation, small explicit counterexamples or numerical checks when they resolve a concrete uncertainty. For derivative checks, state the parameterization, valid domain, perturbation size and tolerance; a mismatch near a nonsmooth point needs interpretation. Record what was actually run. Finite numerical agreement is a consistency check, not proof of an identity, convergence theorem or universal guarantee. A valid counterexample can disprove a universal claim within its stated assumptions.

## Recover the complete algorithm

Check that a knowledgeable reader can follow the core computation, including:

- Inputs, outputs, estimated variables, objective or update rule and necessary assumptions.
- Initialization, priors or gauge choices, state carried between steps and any reset behavior.
- Order of updates, relinearization or iteration, stopping/failure conditions and handling of unavailable measurements where relevant.
- Training, calibration, offline preprocessing and online inference boundaries; information available at each stage.
- Essential parameter choices and dependencies that change the algorithm, not an inventory of configuration flags.

Do not infer omitted initialization or solver settings from common practice. State the missing dependency and explain which claim or reproduction it affects. A concise algorithm or connected prose may suffice; do not add pseudocode solely for appearance.

Scope complexity explicitly: variables that grow, module versus full pipeline, per-step versus total cost, worst-case versus average/amortized cost, and time versus memory. Account for upstream/downstream work when claiming system efficiency. A local constant-size operation does not establish constant cost for the entire system; measured latency is a separate empirical claim.

## Compare mathematics with implementation

Map each consequential mathematical operation to the inspected function/configuration and version. Check residual signs, indexing, coordinate transformations, weighting, approximations, update order, thresholds and initialization. Inspect the path used for the reported results, not merely a similarly named prototype.

Classify a discrepancy as a notation error, missing condition, different implemented approximation, incomplete implementation, or unresolved mismatch only when the evidence permits. A correct formula does not prove that the code implements it; matching code does not prove that the formula or inference is correct. Passing software tests alone establishes neither mathematical validity nor scientific novelty.

Do not modify the algorithm or rerun/replace experiments as an unannounced part of prose revision. Make supported manuscript corrections within the authorized scope. If a remedy changes the actual computation, identify the required code/analysis work and affected results; perform it only when that work is authorized. Keep previous results distinct from results produced after a change.

## Match the conclusion to the mathematics

| Established result | Additional claim requiring its own basis |
|---|---|
| Exact result for a fixed model or linearization | Exact solution of the original nonlinear or subsequently updated problem |
| Local property or sufficient condition | Global guarantee, necessary condition or equivalence |
| Numerical stability in inspected computations | Theoretical convergence or asymptotic consistency |
| Parameter identifiability | State observability under a particular dynamics/input/measurement model |
| More information under a stated model | Better realized estimation accuracy in every setting |
| Unbiased measurement noise | Unbiased nonlinear estimator |
| Empirical agreement | Mathematical proof |

Use [theory-and-mechanisms](theory-and-mechanisms.md) for observability, safety, causal and mechanistic claims. Keep a useful formal result at its established scope rather than remove it merely because it does not prove system-wide performance.

## Record findings and verify revisions

For each checked core equation or claim, retain a compact record. Routine consecutive steps may share one entry if its coverage is explicit. Keep this record outside clean manuscript prose.

| Equation/claim locator | Assumptions and dependencies | Independent derivation/check performed | Code/config locator and check, if available | Finding and supported scope | Status / unexamined coverage |
|---|---|---|---|---|---|

Use statuses such as `supported under stated assumptions`, `error found`, `unresolved`, `not checked`, and `not applicable`. An empty cell is unknown, not a pass. Describe the smallest justified correction and how it was or will be verified. Separate a confirmed error from a missing explanation and an untested suspicion.

After a correction, recheck dependent equations, algorithm descriptions, complexity statements, claimed results and affected abstract/captions/conclusion. Preserve assumptions when shortening or moving a proof. Do not report a complete audit, executed check or formal verification unless that work was actually completed at the stated scope.
