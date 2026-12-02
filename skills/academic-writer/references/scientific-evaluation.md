# Organize evaluations around scientific questions

Use for experimental design, results organization and evidence review. Writing can expose a design gap but cannot supply an experiment that was never run.

## Give each comparison a defined purpose

| Purpose | What it can establish | What it cannot establish alone |
|---|---|---|
| External comparison | Relative behavior against relevant published approaches under specified conditions | Fair superiority when inputs, tuning, hardware or budgets differ |
| Component ablation | Effect of a controlled change in the tested system | Unique mechanism if capacity, training or other factors also change |
| Robustness/sensitivity | Response to measured perturbations within a defined range | Universal robustness or safety |
| Generalization/transfer | Performance on genuinely new conditions with a stated selection history | Untouched-test status for reused data |
| Mechanism analysis | Discrimination among specified explanations | Causation from a descriptive trajectory alone |
| Boundary/negative result | A condition under which the method fails or loses benefit | A universal impossibility without suitable argument |
| Runtime/resource evaluation | Feasibility under a specified platform, load and measurement protocol | A hard real-time guarantee from average timing |
| Reliability/implementation check | A measured failure rate, consistency or specified fault response | Scientific novelty merely because checks passed |

Use semantic experiment names tied to these purposes. Do not relabel an uncontrolled development comparison as an ablation.

## Make comparisons fair and informative

Check task definition, sensing/privileged information, training and tuning budget, compute, initialization, data split, termination rules, metrics and evaluation conditions. Explain unavoidable differences and narrow the inference.

Do not invent baseline outcomes or predict a method's failure as an observed result. A LiDAR method is not assumed to fail because visible illumination disappears. If no external comparison is available, state the supported internal comparison and the missing contextual evidence.

A comparator with privileged information is not automatically an attainable performance upper bound. State its architecture, optimization and information advantage. The label “oracle” requires a precise meaning; it does not establish optimality.

Match the comparison to the contribution. A complete system outperforming another system does not isolate a new marginalization, estimator or training rule. For a component-attribution claim, inspect a comparison that holds the relevant remaining factors constant, or narrow the claim. Theoretical, resource and descriptive contributions can require different evidence; do not demand an ablation where there is no meaningful intervention.

## Establish what the metric measures

Define the measured quantity, unit, reference, aggregation, time interval and analysis set. Distinguish reference measurements from error-free ground truth. Inspect the reference's uncertainty, synchronization, calibration and any shared inputs with the evaluated method when they affect inference. Label real, simulated and hybrid measurements accurately.

Check preprocessing, exclusion and screening before interpreting robustness. Performance on externally screened observations does not establish resistance to the original corruptions or credit the new method with rejecting them. Keep the fraction and reason for exclusions visible when consequential.

For trajectory or spatial evaluation, record the alignment group, fitted degrees of freedom, fitting interval and information used. A rigid alignment, scale correction or full-trajectory fit can remove different errors. Post-hoc reference alignment may be appropriate for a stated benchmark, but its error is not automatically online absolute accuracy. Do not label all alignment leakage; determine the intended estimand and whether the protocol used unavailable future/reference information for the claimed task.

Report trajectory/sample coverage, early termination, failed runs and the denominator alongside conditional errors. Comparing only each method's successful subset can reward failure. Where appropriate, show both common-support comparisons and overall completion/failure so that a matched subset does not conceal exclusions. Do not impute missing outcomes or claim a fair common analysis set without inspecting the actual masks.

## Preserve experimental units and dependence

Distinguish independent training runs, resumed checkpoints, data subjects/sites, evaluation scenarios, episodes, repeated measurements and frames. Identify what was randomized, selected and held constant.

- Do not treat thousands of frames or rollouts as thousands of independent training replicates.
- Check whether variants share a checkpoint, seed, dataset, participant, scene or tuning history.
- Retain paired designs where comparisons use the same units; preserve the pairing in summaries.
- Report actual repeats and variability. Do not prescribe a universal three-to-five-seed adequacy rule.
- Keep reused development or validation data separate from untouched test data by actual use.
- Identify failed/missing trials and survivor-only metrics; do not quietly change the analysis set.

When data support calculation, specify the estimator, level of aggregation and uncertainty method. Do not generate SD, confidence intervals or significance from insufficient summaries. Few runs may leave substantial uncertainty; qualify the conclusion at that scope.

## Read outcomes together

A method can reduce collisions while increasing delay, improve mean performance while worsening a tail, or improve success-conditioned progress while reducing success. Keep relevant tradeoffs visible. Report estimates and denominators instead of “passed” or “validated” alone.

Choose experiments because they distinguish explanations or establish scope. Do not recommend a long generic list when one missing comparison determines the central inference.

## Methodological source

Agarwal et al., *Deep Reinforcement Learning at the Edge of the Statistical Precipice*, NeurIPS 2021 ([paper](https://proceedings.neurips.cc/paper_files/paper/2021/file/f514cec81cb148559cf475e7426eed5e-Paper.pdf)), discusses uncertainty in few-run RL evaluation and the limits of aggregate point estimates. Use its methods only when appropriate to the actual design; it does not supply a universal minimum run count or substitute for study-specific analysis.
