> **Exercise note — outside the manuscript:** This manuscript uses wholly synthetic study materials, measurements, and anonymous background records supplied for a writing exercise. The background records are not publications and are not presented as citations. No web search, new experiment, or hardware evaluation was performed.

# Short range histories for local navigation: controlled gains and delay sensitivity in a simulator

## Abstract

A local navigation controller must respond to obstacles using observations that may become outdated before its commands take effect. We examined whether a short range history improves waypoint navigation relative to current geometry alone, and how additional delay affects the selected temporal policy. A differential-drive robot was evaluated in static clutter, crossing-obstacle scenes, and narrow passages. The temporal policy received four scans spanning 150 ms; a matched single-frame policy received four copies of the current scan. Four independently trained runs per learned method were evaluated on the same 60 held-out scenarios per family. At the common 50 ms delay, temporal-policy success averaged 88.8% in moving-obstacle scenes, compared with 70.0% for the single-frame policy, while collisions totaled 24 versus 54 across 240 evaluations per method. Success differences were smaller in static clutter and narrow passages. Increasing delay to 240 ms without retraining reduced temporal-policy success to 62.5% and increased collisions to 74. A comparator with privileged state inputs achieved higher mean success but was not an input-matched baseline. These descriptive results support the utility of brief range history in the tested dynamic scenes while identifying delay sensitivity as a substantial limitation. They do not establish velocity estimation, general safety, or physical deployment readiness.

## Introduction

Local navigation from range measurements offers a compact control problem: a robot receives nearby obstacle geometry and a waypoint direction, then selects linear and angular commands. A current scan, however, does not directly distinguish different obstacle motions that produce the same instantaneous geometry. Consecutive scans can supply additional context, although their changes also reflect the robot's own movement. This makes temporal input a plausible design choice without making it equivalent to an explicit velocity measurement.

The present study examines one implementation of that choice. Its primary comparison holds network architecture and training setup constant while replacing repeated current-scan channels with four consecutive scans. Static clutter and narrow passages provide contrasts to scenes containing moving obstacles. They help distinguish a broadly increased success rate from a benefit concentrated in a particular navigation condition. An analytic range-reflex controller supplies an internal reference, while a policy receiving simulator state shows performance under an expanded information set.

Temporal context also depends on when observations reach the control loop. A history that helps at a short delay may describe a situation that has already changed when a command is applied. We therefore ask two bounded questions: how does four-scan input change success across the three scene families, and how does additional sensor-to-action delay affect the already selected temporal policies? The contribution is an empirical comparison and characterization of its limits, rather than a new learning algorithm or a claim that temporal navigation is itself novel.

## Methods

### Task and observations

The simulator represented a differential-drive disk with radius 0.22 m navigating to a visible local waypoint. Arrival within 0.25 m, contact, or a 35 s timeout ended an episode. Dynamics were integrated at 100 Hz and commands issued at 20 Hz. Linear and angular speeds were bounded by 0.8 m/s and 1.8 rad/s, respectively. All controllers shared a first-order actuator lag with a 0.08 s time constant, level floors, and fixed friction.

Observations comprised 36 radial ranges covering 360 degrees, clipped to 4 m, and waypoint bearing in robot coordinates. Range noise was independent, zero-mean Gaussian with a 0.015 m standard deviation, with clipping before policy input. The bearing was supplied by the task. Thus, absence of global pose did not imply absence of directional guidance. R, F, and T received no global position, robot velocity, obstacle identity, or future trajectory.

Tests included static clutter, moving disks crossing the direct route, and static narrow passages. Moving disks had radius 0.20 m and speeds between 0.2 and 0.6 m/s; their precomputed paths did not respond to the robot. Passage widths ranged from 0.55 to 0.85 m. Main-test acquisition-to-application delay was 50 ms for every controller. Sensor dropout was not modeled.

### Controllers and training

The geometric reflex controller, R, selected the ray minimizing 0.7 times absolute waypoint-bearing error plus 0.3 divided by range, with range floored at 0.05 m. It set speed to `min(0.8, 1.2 × max(front clearance − 0.22, 0))` m/s. Turning was proportional to the selected heading and saturated at 1.8 rad/s. Its weights were tuned once on validation scenes.

The single-frame policy, F, received four copies of the current scan plus sine and cosine of waypoint bearing. The temporal policy, T, instead received scans from the current time and 50, 100, and 150 ms earlier. Initial histories were padded with the first scan. Both used two 128-unit hidden layers with tanh activations and bounded command outputs, with identical architecture and parameter counts. No explicit conversion of range differences to obstacle speed was performed. The state-informed comparator, P, added true robot linear and angular velocities and the closest obstacle's relative position and velocity. Its additional inputs also increased its parameter count.

Each learned controller had four independently initialized training runs, each using independently sampled scenes from the same training distribution. PPO training used three million simulator steps, batch size 2,048, minibatches of 256, ten epochs per update, learning rate 0.0003, discount 0.99, GAE parameter 0.95, clipping 0.2, and entropy coefficient 0.01. Reward combined waypoint-distance reduction, a 0.01 per-step penalty, a reward of 5 for arrival, and a penalty of 5 for contact. Obstacle velocity did not enter reward shaping.

### Selection and evaluation

Every 100,000 training steps, policies were evaluated on 30 validation scenes per family. Each run retained the earliest checkpoint attaining its highest average validation success. The temporal candidate was selected by mean validation success across its four runs; all four were tested. No test score entered selection. Test scenes and metrics were frozen beforehand and were distinct from training and validation scenes.

The locked test contained 60 scenarios per family, specifying geometry, start and goal, obstacle paths, and sensor-noise streams. All methods and runs shared these scenarios. R was evaluated once per scenario. Learned-method summaries report the mean and sample standard deviation of success percentages across four training runs; their 240 evaluations per family are not 240 independent scenarios. Success, collision, and timeout were mutually exclusive. Completion times were means restricted to successful episodes. No inferential tests or confidence intervals were computed.

Additional moving-obstacle tests applied 120 and 240 ms delays to the selected T policies through timestamped buffering, retaining the common actuator dynamics and scene bank. Neither retraining nor checkpoint reselection occurred.

## Results

### Performance across scene families

The largest T–F success difference occurred with moving obstacles: 88.8% versus 70.0%, an increase of 18.8 percentage points (Table 1). Across the four runs, T recorded 213 successes, 24 collisions, and three timeouts; F recorded 168 successes, 54 collisions, and 18 timeouts. Static-clutter success was already 90.0% for F and rose to 92.5% for T. In narrow passages, T reached 79.2% versus 75.8% for F, while both accumulated 24 timeouts. The temporal input therefore accompanied a much larger improvement in crossing scenes than in either static scene family.

**Table 1. Main-test outcomes at 50 ms sensor-to-action delay.** Learned-method success is the mean ± sample SD across four independently trained runs, each evaluated on the same 60 scenarios per family. Counts aggregate 240 evaluations for F, T, and P; R has 60 evaluations and no training-run SD. S/C/T denotes success/collision/timeout counts. R: geometric reflex; F: single-frame policy; T: temporal policy; P: state-informed comparator. Source: supplied main-results CSV.

| Scene family | Controller | Success (%) | S/C/T counts | Evaluations |
|---|---|---:|---:|---:|
| Static clutter | R | 86.7 | 52 / 5 / 3 | 60 |
| Static clutter | F | 90.0 ± 1.4 | 216 / 16 / 8 | 240 |
| Static clutter | T | 92.5 ± 1.0 | 222 / 11 / 7 | 240 |
| Static clutter | P | 94.2 ± 1.0 | 226 / 8 / 6 | 240 |
| Moving obstacles | R | 61.7 | 37 / 18 / 5 | 60 |
| Moving obstacles | F | 70.0 ± 3.0 | 168 / 54 / 18 | 240 |
| Moving obstacles | T | 88.8 ± 1.6 | 213 / 24 / 3 | 240 |
| Moving obstacles | P | 93.8 ± 1.6 | 225 / 10 / 5 | 240 |
| Narrow passages | R | 71.7 | 43 / 10 / 7 | 60 |
| Narrow passages | F | 75.8 ± 2.2 | 182 / 34 / 24 | 240 |
| Narrow passages | T | 79.2 ± 2.2 | 190 / 26 / 24 | 240 |
| Narrow passages | P | 84.2 ± 2.2 | 202 / 16 / 22 | 240 |

P achieved the highest mean success in all families, including 93.8% with moving obstacles. Its advantage over T was not uniform across every run: both succeeded in 49 of 60 narrow-passage scenarios for run 691. R achieved 86.7% success in static clutter but 61.7% with moving obstacles. These comparisons retain the distinction between an internal analytic reference and the information-advantaged P controller.

### Delay, failures, and computation

T's moving-obstacle success fell to 80.8% at 120 ms delay and 62.5% at 240 ms (Table 2). The latter was 26.3 percentage points below its 50 ms result, with collisions increasing from 24 to 74. In 49 of those 74 collisions, the last scan available during command computation preceded the obstacle's crossing of the robot's projected route. The proposed Figure 1 would display the scene comparisons alongside each policy run's response to delay.

**Table 2. Delay sensitivity of the selected temporal policies in moving-obstacle scenes.** Success is mean ± sample SD across the same four trained policies and 60 reused scenarios. Counts aggregate 240 evaluations per delay. The 50 ms row reproduces Table 1; additional delays involve no retraining. Sources: supplied main-results and delay-results CSVs.

| Delay (ms) | Success (%) | Successes | Collisions | Timeouts |
|---:|---:|---:|---:|---:|
| 50 | 88.8 ± 1.6 | 213 | 24 | 3 |
| 120 | 80.8 ± 2.2 | 194 | 38 | 8 |
| 240 | 62.5 ± 2.2 | 150 | 74 | 16 |

Joint inspection by two annotators classified T's 24 main-test moving-obstacle collisions as late turn initiation at the first crossing (10), turning toward a second disk (eight), or contact while leaving the goal neighborhood (six). These descriptive categories had no inter-rater reliability estimate. Successful-episode mean times ranged from 8.1–8.4 s for T and 7.8–8.2 s for F in moving scenes; the differing success sets preclude an unconditional efficiency comparison.

On the specified single-threaded 3.1 GHz x86 CPU, T's batch-one forward pass had median duration 0.18 ms and 95th percentile 0.24 ms over 10,000 warm-start inferences. These measurements excluded sensing, communication, and actuation.

## Discussion

The matched F–T comparison supports the utility of short temporal input under the tested conditions, with its clearest benefit in moving-obstacle scenes. Equal architectures and training settings make additional model capacity an unlikely explanation for that comparison. Nevertheless, range history mixes obstacle motion, robot motion, and changing geometry. The observed improvement does not demonstrate that the network estimates obstacle velocity or identify which temporal features it uses.

The delay experiment limits the practical interpretation of the main result. Increasing delay in already selected policies reduced success and increased collisions despite retaining their sensory histories. The timing annotations are consistent with delayed reactions, but do not separate all closed-loop feedback effects. At 240 ms, T's success approached R's 50 ms result; this is a comparison across delay conditions, not evidence of equivalence. Because delayed F and P evaluations were not supplied, the experiment does not establish their relative sensitivity or a delay threshold at which temporal input ceases to help.

P's higher averages show what occurred with additional simulator state and parameters; they do not establish an oracle bound or isolate the benefit of any single added variable. Likewise, narrow-passage timeouts and the run-level tie caution against uniform rankings. The tested passage widths support conclusions about these bottlenecks, not arbitrary geometric complexity.

Four training runs characterize observed training variability, while reuse of a fixed scene bank limits interpretation of pooled counts. Aggregate CSVs cannot recover paired episode outcomes for scene-level tests or bootstrap intervals. The results remain descriptive. All experiments used one simulator with nonreactive obstacles, fixed friction, and no modeled dropout; neither cross-engine transfer nor physical sensing was evaluated.

Fast policy inference is compatible with the computation required by a 20 Hz controller on the measured processor, but is not an end-to-end latency measurement. Passing unit and interface tests and small export errors address implementation behavior, not collision avoidance or deployment readiness. No hardware or hardware-in-the-loop evidence supports such a claim. The study also does not determine an optimal history length or establish novelty relative to published temporal policies.

## Conclusion

Four consecutive range scans improved simulated waypoint success most clearly in crossing-obstacle scenes when compared with a policy of identical architecture using only current geometry. Additional sensor-to-action delay substantially reduced that performance without retraining. The supported result is therefore conditional: this short-history design helps under the tested observation timing and scene distribution, while remaining sensitive to stale inputs and unresolved bottleneck failures. Its value for physical navigation and its position relative to published methods remain unestablished.

## Proposed figure

**Figure 1. Temporal-input benefit and delay sensitivity.** Panel A would show per-run success percentages for F, T, and P across the three scene families, with mean ± sample SD and R as a separate reference marker. Panel B would connect each selected T run's success at 50, 120, and 240 ms in moving-obstacle scenes. Both vertical axes would span 0–100%; symbols would distinguish controllers without relying on color. Each point represents 60 shared test scenarios, not an independent scene sample. Error bars describe training-run dispersion, not confidence intervals. Data would come from the two supplied outcome CSVs. This is a figure proposal; no plot or inferential annotation is reported as generated.
