# Reproducibility and research resources

Use when assessing computational results, method implementation, system or resource contributions, code/data availability, or a requested reproduction. Follow [claim-evidence-audit](claim-evidence-audit.md) for the claim supported by each artifact. Inspect relevant materials; do not require a repository for research that does not use one.

## Trace the result actually reported

For a central result, connect the manuscript claim to the method implementation, configuration, data, raw output, evaluation procedure and final figure/table. Record useful paths, versions and locators in the existing project context rather than creating a new file for every stage.

- Check that the code implements the stated algorithm, including initialization, approximations, update rules and stopping conditions. A planned module or callable stub is not an implemented capability.
- Match input data, preprocessing, splits, exclusions, seeds and checkpoints to the runs used in the paper. Distinguish raw measurements, reference data, simulation and synthetic examples.
- Inspect metric definitions and evaluation code when available. Check alignment, aggregation, failed/missing runs and denominators before interpreting a result.
- Trace plotted and tabulated values to the relevant outputs and transformations. Preserve the distinction between a representative illustration and aggregate evidence.
- Identify version or configuration conflicts. A new implementation does not inherit an older version's results without evidence that the result remains applicable. Do not resolve a mismatch by silently changing a label or selecting a favorable run.

Keep implementation identifiers in reproducibility records when they do not help the main argument. Retain any detail in the manuscript that changes interpretation, such as a required external estimate, an evaluation exclusion or a computational assumption.

## Keep access, inspection and execution separate

Record status for each material claim or artifact, not one blanket “verified” label for the entire project.

| State | What may be said |
|---|---|
| Not supplied or not located | The needed material was not available in the inspected inputs; do not infer that it does not exist |
| Available but not inspected | Access exists, but its contents have not been checked |
| Partly available or inspected | Identify the components and limits actually covered |
| Inspected | State the version, relevant contents and consistency checks performed; inspection is not execution |
| Execution attempted | State the command/procedure and observed outcome, including failure or incomplete coverage |
| Independently rerun and compared | Identify the data, environment, configuration, outputs, comparison criterion and any discrepancies |

Keep author-reported completion distinct from direct inspection or execution. A repository landing page, dependency installation, successful import, compilation or unit-test pass does not establish reproduction of a paper's findings. A matching result on one configuration does not establish reproduction of every reported result. Use a scientifically justified comparison criterion; do not demand bitwise equality for all stochastic or platform-dependent computations.

## Check availability claims against actual contents

Before writing “open source,” “fully released” or “reproducible,” examine the claim's scope and the relevant accessible artifacts:

- Confirm the stated URL or archived release is accessible in the intended context. Record access limits, private access or a planned release accurately. Access through an authenticated account alone does not establish public availability.
- Inspect the actual core implementation, rather than infer completeness from a README, directory list or project title. Identify missing modules and placeholder implementations.
- Record the license files and stated terms actually present for code, data and other included resources. Do not infer reuse permission from public access, or make legal conclusions from an uninspected license.
- Check required dependencies, environment instructions and external services, including consequential version constraints.
- Check needed data, weights, calibration, configurations and evaluation inputs. If distribution is restricted or a component is obtained separately, state the available access route and remaining limitation.
- Check whether the documented commands connect inputs to the principal results and figures, with necessary initialization and parameters. Reading commands is not evidence that they run successfully.

Describe partial availability precisely. A public inference implementation with unavailable training data may still be useful, but it does not support an unrestricted claim that every result can be independently reproduced. Do not invent a release date, license, download link or reason for withholding data.

## Assess the contribution on its own terms

A complete system, benchmark, dataset or reproduction resource can be a principal scholarly contribution when it provides a useful new capability, coverage, measurement or basis for independent research. Assess the intended use, relevant alternatives, evidence of utility, operating limits and practical accessibility. Do not require a new theorem to justify that contribution.

Equally, a repository's existence or the amount of implementation work does not establish novelty or utility. Explain what the resource enables and what the evaluation supports. Keep system reliability or implementation consistency evidence central when it answers the research question; relocate routine delivery records when they do not.

## Respect the requested work

A request to revise prose or audit a manuscript does not by itself authorize changing the algorithm, replacing source results or launching costly training and experiments. Inspect and perform the work already authorized by the task. When an actual implementation or data change is required, distinguish that action from an editorial correction, state the affected evidence, and continue independently supported revisions.

For an authorized reproduction, use the relevant version and preserve existing outputs. Record the execution and comparison actually performed. If resources, access or necessary inputs prevent completion, report the precise unperformed part; do not describe a setup check as a successful reproduction.

Deliver concise availability wording, material inconsistencies, verified checks and exact remaining actions. Update dependent manuscript claims and captions when evidence changes. Keep operational logs outside the paper unless their contents are scientifically consequential.
