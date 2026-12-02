# Theory, mechanisms and claim boundaries

Load when a manuscript claims a mechanism, identifiability, impossibility, safety guarantee, information boundary or causal audit. These are proof and reporting obligations, not instructions to decorate every paper with theorems.

## Choose the warranted claim

| Claim type | Required basis | Acceptable scope |
|---|---|---|
| Observation | Defined measurement and actual data | Studied conditions and sampling uncertainty |
| Diagnostic interpretation | Observation linked to alternatives and discriminating checks | Supported explanation, with unresolved alternatives |
| Mechanistic hypothesis | Explicit proposed pathway and testable implications | A candidate explanation unless identified by evidence |
| Formal result | Defined model, assumptions, quantifiers and valid argument | Exactly the proved model and domain |
| General empirical method | Operational procedure, rationale and evaluation across relevant settings | Demonstrated applicability and stated transfer limits |

Do not promote an observation to a theorem, or a local code check to a community-wide causal protocol, by changing its name. A valuable empirical boundary can remain empirical. A protocol contribution needs defined inputs, interventions, decision rules, failure classes, reproducibility and evidence of usefulness beyond its original implementation.

Before strengthening a claim, fill: `claim | type | system/population | assumptions | input/intervention class | proof/test | rival explanation/counterexample | conclusion scope`. If a necessary element is missing, narrow the wording or state what is still needed. Preserve existing evidence; do not invent experiments or proofs.

## Decide whether a formal statement helps

Use a theorem, proposition, lemma or corollary when a precise result and its conditions carry the argument or provide a useful step that readers need to distinguish from surrounding explanation. Judge its scientific or logical role, not the number of formal environments. A supporting lemma need not be a separate novelty claim.

For each formal statement, check what it establishes, why the paper needs it, whether its assumptions and quantifiers are explicit, and whether the proof supports exactly that conclusion. Use [mathematical-audit](mathematical-audit.md) to independently check the derivation and implementation relation. A proof sketch or numerical check must retain its actual status.

Present standard identities, routine optimization steps and implementation consistency as attributed background or ordinary derivation when that is clearer. Do not rename a standard identity as a new theorem, invent terminology to imply novelty, or convert an empirical observation into a proved result. If removing a formal environment, retain the necessary assumptions, derivation and references. Keep a genuine theoretical contribution visible even in an empirically oriented paper.

## Observability and indistinguishability

1. Specify the state, unknown quantity, dynamics, observation function, noise model, initial-state knowledge, input history and observation horizon. Separate instantaneous sensing from inference from a sequence.
2. Define which state pairs or parameter values must be distinguishable, under which admissible inputs. Structural non-identifiability, poor conditioning and estimator failure are different claims.
3. For a symmetry argument, exhibit the transformation and verify both dynamics and observation invariance. Equality of observation distributions under the specified input histories is stronger than similar readings in a few runs.
4. Identify where the symmetry stops applying: boundaries, texture, landmarks, additional sensors, environmental dynamics or privileged state. Analyze the actual measurement model rather than the name of a sensor.

In a spatially homogeneous environment, translation invariance of range observations may hide absolute position. It does not by itself prove velocity is unobservable. To claim a velocity ambiguity, construct different velocity histories satisfying the same stipulated dynamics and inputs that yield indistinguishable observations. Check known initial velocity, inertial history, drag depending on velocity, wind and any motion-dependent cue. An IMU does not automatically resolve every ambiguity, nor may its information be silently discarded.

Keep the distinction between an idealized proposition and the tested implementation. Finite failures may motivate or illustrate a proposition; they do not prove its universal quantifier. Successful runs outside the model do not logically contradict it unless its assumptions also hold.

## From a failure case to a mechanism

Replace incident chronology with a hypothesis, a discriminating prediction, measurements and alternatives. Keep the chronology or trace only where it establishes timing or a proposed causal path. Relate the case to systematic variation in the suspected factors; a vivid example alone does not establish prevalence or necessity.

For a single tracked point in a common reference frame, range rate is the line-of-sight component of relative velocity: `dr/dt = r_hat · (v_target - v_sensor)`. It is not the target's full velocity. If measurements come from angular bins, changing visible surfaces, occlusion or association can further affect a finite difference. Define the measurement before asserting what missing bearing rate makes impossible. A counterexample or identifiability argument must include the actual sensor and motion model.

## Safety and operating envelopes

An average measured latency and a tilt limit do not establish a worst-case safe set. Before calling a curve a safety guarantee, specify geometry and clearance, detection range and uncertainty, relative motion, latency bounds, sampling and processing delays, actuator dynamics, attainable control, initial conditions and disturbances. Distinguish sufficient from necessary conditions and state what happens outside the certified assumptions.

When only simplified assumptions or measurements are available, label the result as a model-derived estimate, a feasibility illustration or an empirical operating region, as appropriate. Do not silently treat worst-case bounds as means or convert actuator limits into immediately available acceleration.

[Falanga, Kim and Scaramuzza, 2019](https://rpg.ifi.uzh.ch/docs/RAL19_Falanga.pdf), Sections I-C and II, is a primary example of making the model explicit before deriving a latency/actuation relationship. Its assumptions include a specified planar dynamical model and restrictions on sensing and motion. Reusing its conclusion requires checking those assumptions against the new system; cite the derivation rather than only its motivating topic.

## Leakage audits and causal language

Define the forbidden information, the allowed information, the computation being audited and the causal question. Training-time privileged information, deployment inputs, evaluation leakage and statistical confounding are distinct issues.

For an implementation audit, identify all relevant paths, normalization/state caches, resets, data splitting and evaluation dependencies. Specify the interventions, what is held fixed, comparison tolerances, positive controls that should reveal a leak and negative controls that should not. Distinguish intervening on an input to a fixed computation from changing the physical environment, which can legitimately change future sensor readings and actions.

Report the tested intervention family, implementation version and coverage in reproducibility material. Finite tests support absence of detected dependence over that coverage, not universal zero leakage. A formal noninterference claim needs a defined program/model and an argument covering the stated paths. An implementation noninterference result alone is not identification of a physical or biological causal effect.

## Privileged references and fair comparisons

An estimator supplied with true state is a privileged-information comparator. Its measured performance is not automatically a mathematical upper bound: the policy, optimization, objective and feasible information/action sets matter. Reserve “upper bound” for a proved bound or an explicitly qualified benchmark convention; otherwise name the comparator and explain the information advantage.

Choose baseline stressors from the actual sensor and algorithm model. Do not assume an active LiDAR method fails solely because visible illumination is absent. Distinguish lighting, geometry, reflectivity, range, motion and calibration, and test the claimed limitation fairly. [FAST-LIO2's primary author record](https://arxiv.org/abs/2107.06829) identifies it as a LiDAR-inertial method; this record is used only to check the comparator's modality, not to substantiate uninspected performance claims.

## Place the reasoning where it matters

Put the question, decisive assumptions, method rationale, scientific comparison and claim limits in the manuscript. Put long derivations, exhaustive traces, identifiers and reproducibility details in a suitable appendix or repository, with a traceable reference. Keep an implementation detail in the main text whenever removing it would change how a reader assesses the scientific result.

Finally check the title, abstract, contributions, captions, Discussion and conclusion for stronger claims than the body establishes. Report the specific mismatch and repair the affected passages consistently.
