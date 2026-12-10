# Robotics profile

Use for robotics, SLAM, UAV autonomy, planning, control and related simulation or benchmark papers. Apply the appropriate study-design profile as well. A system, dataset or measurement protocol can be a scholarly contribution; the contribution need not be a new theorem.

## Establish the scientific object

Before outlining, identify the task, environment class, sensing/actuation assumptions, unresolved limitation, proposed intervention and observable prediction. Replace a build-specific question such as “does this release pass?” with the scientific question supported by the supplied evidence. If no generalizable question is supported, report that gap and retain a bounded engineering contribution.

Distinguish five kinds of statement:

| Statement | Evidence needed |
| --- | --- |
| A method improves a measured outcome | Comparable tasks, metrics, inputs and uncertainty |
| A component explains an improvement | A controlled intervention addressing rival explanations |
| A behavior transfers | A defined shift and evaluation outside the development conditions |
| A theoretical boundary holds | Explicit assumptions and a valid derivation or proof |
| A system works under stated conditions | End-to-end task evidence and documented operating limits |

Do not infer a mechanism from one failure, infer generalization from a renamed holdout, or promote a diagnostic code audit into a community-wide protocol without protocol definition and validation.

## Preserve the information contract

State available observations, latent states, estimated states, training-only privileged information, deployment inputs, reference trajectories and external infrastructure separately. A pipeline using state estimates is not automatically “odometry-free.” A motion-capture flight is physical evidence with external state information. A policy rate is not an end-to-end perception-to-actuation delay.

For localization/SLAM results, distinguish reference accuracy from the estimator's accuracy. Report the trajectory alignment, fitted degrees of freedom, fitting interval and coverage. Post-hoc aligned trajectory error is a defined benchmark quantity, not automatically real-time absolute localization error. Keep failed/incomplete tracks and external screening visible. Use [scientific-evaluation](../references/scientific-evaluation.md) to audit the actual metric and comparison set.

For observability, invariance or safety claims, consult [theory and mechanisms](../references/theory-and-mechanisms.md). Specify the observation map, admissible motions, nuisance variables and equivalence being claimed. Identical readings under a restricted symmetry do not prove impossibility for every sensor or control policy. Derive any avoidance envelope from the actual geometry, delay model and control authority; identify uncertainty and the validity region.

## Organize methods and experiments

Explain each method choice through the problem it resolves, its assumptions and its consequence. Give equations enough definitions to be checked, but do not recreate a software call graph as the methods section.

Use [mathematical-audit](../references/mathematical-audit.md) for estimator/optimizer derivations and their implemented path, including initialization, priors, weighting, gauge/rank assumptions and approximation scope. Standard elimination identities do not establish new theory or global correctness after nonlinear updates. System capability and reusable implementation can be primary contributions when supported on their own terms.

Order experiments by their inferential role: main comparison, component intervention, distribution shift, boundary/failure analysis and computational feasibility. Use only roles justified by available evidence. A development sequence becomes an ablation only when its comparisons isolate the relevant variable. Preserve chronology in the evidence record when it affects model selection or test independence.

Before recommending a baseline, check task compatibility, sensing modality, available state/map information, training data, compute budget, control limits and implementation status. An external method and an internal ablation answer different questions. Label a privileged-information oracle as such; do not present it as an equally informed competitor. Avoid assembling named methods into an apparently valid baseline without verifying that their interfaces and assumptions fit.

Report the experimental unit: training run, episode, map, route, robot or site. Separate variation across independently trained policies from variation across rollouts of one policy. Choose repetition and uncertainty summaries for the claim and data; do not enforce a universal three-to-five-seed rule. Keep failures and denominators visible, and label statistics conditional on successful trials.

## Make learning contributions visible

For a robot learning paper, test a compact introduction, related work, method, experiments and conclusion structure against current exemplars and the venue. Explain information flow from problem and physical constraint through representation, state update, policy and control, then training. Reserve comparison details for evaluation. Combine or split sections to match the science.

Distinguish a new optimizer from representation or policy design, training objectives and deterministic control or safety mechanisms. Name the strongest supported layer positively. If unclear, map each component by learned versus fixed and deployed versus training-only. Check the sampling and likelihood evaluation points, any projection, termination versus truncation, masks, timing, coordinates and fallback against the version actually run. Do not downplay a contribution to representation simply because optimization is standard.

Where training is part of the claim, consider one diagram of learning signals and the deployment boundary and a separate data plot of learning dynamics from actual runs. Test the draft from both learning and control perspectives. If a track is lost, separate completion from fragment error. Use one failure legend and one denominator definition across text, table and plot. Never report a failed sequence as completed because a prefix has a score.

## Separate academic and project information

Use concepts in headings and the argument: sensing degeneracy, component contribution, cross-engine transfer, environment shift or failure regime. Retain standard dataset/sequence identifiers when they enable comparison. Map internal run codes to semantic labels in the reproducibility record instead of losing traceability.

Keep details in the main text when they affect inference: sensor calibration, synchronization, sampling, latency, hardware for timing, controller limits, exclusions and model-selection procedure. Move release candidates, commit histories, test counts, export logs and installation instructions to a reproducibility appendix or repository unless they are themselves the research object. Moving a fact must not hide leakage, post-selection or a failed trial.

Physical experiments should match the claim. Simulation can support a simulation, theoretical or algorithmic claim; it does not establish physical transfer. A brief hardware test does not establish broad deployment safety. Determine a venue's actual requirements from current official guidance rather than promising acceptance or asserting that every robotics paper needs the same experiments.

## Figure narrative

Prefer a figure sequence in which each item resolves a question:

1. Task/assumption schematic: what information and physical constraints define the problem?
2. Method representation: what changes relative to the alternative, and why should it matter?
3. Main comparison: how large is the effect under comparable conditions?
4. Mechanism or boundary: when does the advantage disappear, and does a prediction explain that pattern?
5. Feasibility/tradeoff: what computational or physical cost accompanies the result?

This is a menu, not a mandatory five-figure template. Match trajectory overlays to quantitative errors or outcomes, identify the experimental unit and uncertainty in captions, and separate measured results from analytic bounds. A runtime chart should state what is timed and show relevant quality/success tradeoffs. A failure trace belongs in the paper when it tests an explanation, not merely because it was difficult to debug.

## Corpus anchors

Corpus IDs: `vinsmono2018`, `orbslam2_2017`, `robotcar2017`, `egoplanner2021`, `latency2019`, `agileflight2021`, `cpcflight2021`, `softsim2020`.

For background leads within the [per-paper study](../references/corpus-guide.md), select relevant records by manuscript type and evidence role from [the manifest](../corpus/manifest.json); do not load or imitate the whole corpus. These are editorial interpretations of specific papers, not venue-wide rules.

| Need | Record and original source |
| --- | --- |
| System contribution without forced theorem | [vinsmono2018](../corpus/manifest.json#vinsmono2018), [author preprint](https://arxiv.org/pdf/1708.03852) |
| Matched sensing/benchmark comparison | [orbslam2_2017](../corpus/manifest.json#orbslam2_2017), [accepted manuscript](https://arxiv.org/pdf/1610.06475) |
| Dataset coverage and measurement validity | [robotcar2017](../corpus/manifest.json#robotcar2017), [author PDF](https://robotcar-dataset.robots.ox.ac.uk/images/robotcar_ijrr.pdf) |
| Computational bottleneck and tradeoff | [egoplanner2021](../corpus/manifest.json#egoplanner2021), [author-hosted article](https://zhepeiwang.github.io/pubs/ral_2021_egoplan.pdf) |
| Assumptions before a safety/speed boundary | [latency2019](../corpus/manifest.json#latency2019), [accepted preprint](https://rpg.ifi.uzh.ch/docs/RAL19_Falanga.pdf) |
| Transfer plus controlled explanation | [agileflight2021](../corpus/manifest.json#agileflight2021), [accepted manuscript](https://rpg.ifi.uzh.ch/docs/Loquercio21_Science.pdf) |
| New formulation plus bounded physical validation | [cpcflight2021](../corpus/manifest.json#cpcflight2021), [accepted manuscript](https://rpg.ifi.uzh.ch/docs/ScienceRobotics21_Foehn.pdf) |
| Predictive model versus measured behavior | [softsim2020](../corpus/manifest.json#softsim2020), [published article](https://www.nature.com/articles/s41467-020-15651-9) |

The soft-robotics example transfers narrative lessons, not UAV mechanics. The sample is small and purposive. Do not treat publication date as proof of writing provenance, borrow stock phrasing, or treat any published claim as exempt from critical review. Read each record's version and limits before using it.
