> **Exercise note (outside the manuscript):** All study materials, experiments, measurements, and background records in this exercise are synthetic. The manuscript below reports that fictional study; it does not represent real research. The anonymous background dossier is not a set of publications and is not presented as a bibliography.

# Short Range Histories and the Delay Sensitivity of Simulated Local Navigation

## Abstract

A local navigation controller must choose actions from observations that incompletely describe obstacle motion. We examined whether four consecutive range scans improve navigation relative to a current scan when network architecture and training are held constant, and how the selected temporal policies respond to additional delay. A differential-drive robot navigated static clutter, crossing obstacles, and narrow passages using radial ranges and a supplied waypoint bearing. Each learned method had four independently trained runs, evaluated on the same 60 scenarios per family. At a 50 ms acquisition-to-application delay, temporal input increased mean moving-obstacle success from 70.0% to 88.8%; sample standard deviations across runs were 3.0 and 1.6 percentage points, respectively. Gains were smaller in static clutter and narrow passages. For the same temporal policies, success decreased to 80.8% at 120 ms and 62.5% at 240 ms without retraining. These descriptive results support the utility of short sensory histories in the tested crossing scenes, while identifying delay sensitivity that history alone did not resolve. They establish neither explicit velocity estimation nor physical deployment performance.

## Introduction

Local navigation from ranges and a goal direction offers a compact control problem: the robot must reach a nearby waypoint while avoiding contact, without a global map or global position input. A current range scan describes nearby geometry but does not directly supply obstacle velocity. Similar instantaneous geometries can therefore require different responses as obstacles cross the intended route. Consecutive scans could provide useful temporal information, although changes in ranges also reflect the robot's own motion.

The empirical question is whether a short history improves navigation under this restricted information contract, and under which tested conditions that improvement is largest. Adding observations can change both information and model capacity. We address this distinction by comparing a temporal policy with a policy that repeats the current scan across the same input channels. The two networks consequently have the same architecture and parameter count. An analytic reflex controller provides an internal reference, while a separate comparator receives additional simulator state.

Temporal context also leaves a timing problem: the observed history may no longer describe the environment when its resulting command is applied. We therefore examine longer acquisition-to-application delays in the already selected temporal policies. The contribution is a bounded empirical comparison of temporal input and a characterization of its delay sensitivity in one simulator. It does not depend on claiming that temporal navigation policies, the learning algorithm, or the network architecture are new.

## Methods

### Navigation task and observations

A differential-drive disk of radius 0.22 m moved toward a local waypoint in a two-dimensional simulator. Episodes ended within 0.25 m of the waypoint, on contact, or after 35 s. Dynamics ran at 100 Hz and commands at 20 Hz, with linear and angular speed limits of 0.8 m/s and 1.8 rad/s. All controllers shared a first-order actuator lag with a 0.08 s time constant. The main evaluation imposed a 50 ms delay from sensor acquisition to command application.

Observations comprised 36 radial ranges over 360°, clipped to 4 m, and the sine and cosine of the supplied waypoint bearing. Independent Gaussian range noise had zero mean and 0.015 m standard deviation; no dropout was modeled. The range-based controllers received no global position, robot velocity, obstacle identity, or future trajectory. Static clutter, crossing obstacles, and static narrow passages formed the three scene families. Crossing disks had radius 0.20 m and speeds of 0.2–0.6 m/s along precomputed, nonreactive paths. Passage widths were 0.55–0.85 m; floors were level with fixed friction.

### Controllers and controlled comparison

The single-frame policy (F) received four copies of the current scan. The temporal policy (T) instead received the current scan and scans acquired 50, 100, and 150 ms earlier. At episode start, missing history was filled with the first scan. Both used two hidden layers of 128 tanh units and bounded linear and angular outputs. Replacing repeated observations with history preserved model capacity while changing the available temporal information. No explicit obstacle-speed estimate was computed from range differences.

The geometric reflex controller (R) selected the ray minimizing a weighted combination of absolute waypoint-bearing error and inverse clearance, with weights 0.7 and 0.3 and a clearance floor of 0.05 m. For front clearance $c_f$ in meters, its speed was $\min[0.8,\,1.2\max(c_f-0.22,0)]$ m/s. It turned proportionally toward the selected ray, subject to the angular limit. Weights were tuned once on validation scenes. R was an internal analytic implementation, not a reproduced published baseline.

The state-informed comparator (P) added true body-frame linear and angular robot velocity and the closest obstacle's relative position and velocity to T's inputs. Its first layer therefore had additional parameters. This comparator assessed performance with richer information and capacity; it was neither a matched-input competitor nor a formal upper bound.

All learned methods used the same proximal policy optimization implementation and three million simulator steps per run. Settings were batch size 2,048, minibatch size 256, ten epochs per update, learning rate 0.0003, discount 0.99, generalized advantage estimation parameter 0.95, clipping 0.2, and entropy coefficient 0.01. Reward combined waypoint-distance reduction, a 0.01 penalty per step, a reward of 5 on arrival, and a penalty of 5 on contact; it contained no obstacle-velocity shaping.

### Selection, evaluation, and summaries

F, T, and P each had four independent initializations and independently sampled training scenes. Every 100,000 steps, checkpoints were evaluated on 30 validation scenes per family; each run retained the earliest checkpoint with maximal mean validation success. The temporal candidate was chosen by its mean validation success across all four runs, all of which were subsequently tested. Test scenes were distinct from training and validation scenes, and the scene list and metrics were locked before test results were examined.

Each family contained 60 test scenarios specifying geometry, starts and goals, obstacle paths, and noise streams. All methods and training runs shared these scenarios. R was evaluated once per scenario. For T, the moving-obstacle bank was reused at total delays of 120 and 240 ms, implemented with timestamped buffering and the common actuator dynamics. No retraining or checkpoint reselection occurred.

Success, collision, and timeout were mutually exclusive outcomes. Learned-method success is reported as the mean and sample standard deviation of four run percentages. Counts summed across runs represent 240 evaluations of 60 distinct scenarios, not 240 independent training replications. Analyses are descriptive: the aggregate records do not support reconstruction of paired episode tests or scene-level confidence intervals. Completion times are means conditional on success.

## Results

### Temporal input produced its largest gain in crossing scenes

At the common 50 ms delay, T achieved 88.8% mean success in moving-obstacle scenes, compared with 70.0% for F, a difference of 18.8 percentage points calculated before rounding (Table 1). Collisions decreased from 54 to 24 and timeouts from 18 to 3 across 240 evaluations per method. All four T run percentages exceeded all four F percentages in this family, although the shared scene bank limits interpretation beyond these observations.

The corresponding mean success differences were 2.5 percentage points in static clutter and 3.3 in narrow passages. Static success was already 86.7% for R and 90.0% for F. In narrow passages, T retained 24 timeouts, the same count as F, despite fewer collisions. P had the highest mean success in each family, but tied T at 49 successes in one narrow-passage run. Its information and capacity advantages prevent assigning these differences to state information alone.

**Table 1. Main navigation outcomes at a 50 ms acquisition-to-application delay.** Success summaries for F, T, and P are means ± sample standard deviations across four independent training runs; SDs are in percentage points. Each run used the same 60 scenarios per family. R has one evaluation per scenario and no training-run SD. Counts are descriptive totals over the indicated evaluations.

| Scene family | Controller | Success (%) | Successful evaluations | Collisions | Timeouts |
|---|---|---:|---:|---:|---:|
| Static clutter | R: geometric reflex | 86.7 | 52/60 | 5/60 | 3/60 |
| Static clutter | F: single frame | 90.0 ± 1.4 | 216/240 | 16/240 | 8/240 |
| Static clutter | T: temporal context | 92.5 ± 1.0 | 222/240 | 11/240 | 7/240 |
| Static clutter | P: state informed | 94.2 ± 1.0 | 226/240 | 8/240 | 6/240 |
| Crossing obstacles | R: geometric reflex | 61.7 | 37/60 | 18/60 | 5/60 |
| Crossing obstacles | F: single frame | 70.0 ± 3.0 | 168/240 | 54/240 | 18/240 |
| Crossing obstacles | T: temporal context | 88.8 ± 1.6 | 213/240 | 24/240 | 3/240 |
| Crossing obstacles | P: state informed | 93.8 ± 1.6 | 225/240 | 10/240 | 5/240 |
| Narrow passages | R: geometric reflex | 71.7 | 43/60 | 10/60 | 7/60 |
| Narrow passages | F: single frame | 75.8 ± 2.2 | 182/240 | 34/240 | 24/240 |
| Narrow passages | T: temporal context | 79.2 ± 2.2 | 190/240 | 26/240 | 24/240 |
| Narrow passages | P: state informed | 84.2 ± 2.2 | 202/240 | 16/240 | 22/240 |

### Additional delay reduced temporal-policy success

T's mean crossing-scene success decreased to 80.8% at 120 ms and 62.5% at 240 ms (Table 2), losses of 7.9 and 26.3 percentage points relative to its 50 ms result. Collision totals increased from 24 to 38 and 74. Each selected policy showed decreasing success across these delays. F was not evaluated at the longer delays, so this experiment does not measure whether T retains an advantage over F under equally delayed observations.

**Table 2. Delay sensitivity of the same four temporal policies in crossing scenes.** Values summarize the same 60 scenarios per run, without retraining or reselection. Success is mean ± sample SD across runs, with SD in percentage points. The 50 ms row is repeated from Table 1 as the reference condition.

| Total delay (ms) | Success (%) | Successful evaluations | Collisions | Timeouts |
|---:|---:|---:|---:|---:|
| 50 | 88.8 ± 1.6 | 213/240 | 24/240 | 3/240 |
| 120 | 80.8 ± 2.2 | 194/240 | 38/240 | 8/240 |
| 240 | 62.5 ± 2.2 | 150/240 | 74/240 | 16/240 |

### Failures and completion times qualify the success comparison

Joint inspection by two annotators classified T's 24 main-test crossing collisions as late turn initiation at the first crossing (10), turns toward a second disk (8), or contact while leaving the goal neighborhood (6). At 240 ms, the last available scan preceded an obstacle's crossing of the robot's projected route in 49 of 74 collisions. These descriptive observations did not constitute blind causal tests or provide inter-rater reliability.

Among successful crossing episodes, run-level mean completion times ranged from 8.1 to 8.4 s for T and 7.8 to 8.2 s for F. The different sets of successful episodes prevent interpreting these values as an unconditional efficiency ranking. T's narrow-passage timeouts also show that fewer contacts did not eliminate stalled navigation.

**Proposed Figure 1. Temporal-context benefit and delay sensitivity.** Panel A would plot the four F and T run success percentages in each scene family, with mean ± sample SD overlays. Panel B would connect each T policy's crossing-scene success at 50, 120, and 240 ms, distinguishing runs by marker shape. Both panels would use a 0–100% success axis. Each point represents one trained policy evaluated on 60 shared scenarios; error bars describe variation across four training runs, not confidence intervals over scenes. Panel A isolates the temporal-input comparison at matched architecture and delay. Panel B shows sensitivity of the same policies to delay; no delayed F measurements are available. The figure can be constructed from the supplied aggregate tables without inventing trajectories or significance annotations.

## Discussion

The matched comparison supports a specific design finding: replacing duplicate current scans with 150 ms of sensory history improved success most strongly when obstacles crossed the robot's route. Because F and T had the same architecture, the observed difference cannot be attributed to additional network parameters. It remains possible that history helped through several features of closed-loop interaction. The results do not show that the network recovered obstacle velocities or separated obstacle motion from ego-motion.

The smaller static-clutter and narrow-passage gains locate the scope of this finding. Static geometry was comparatively tractable even for the internal reflex controller. Narrow passages retained timeouts and occasional oscillatory turns near bottleneck entrances. Thus, temporal information addressed only part of the navigation difficulty. The state-informed comparator provides context for remaining performance differences, but its larger input layer and privileged observations preclude a clean estimate of the value of any individual state variable.

The delay experiment establishes a second constraint on the tested design. Holding trained policies fixed while increasing delay reduced success and increased collisions. The scan-timing annotations are consistent with delayed reactions, but they do not isolate that explanation from other closed-loop effects. Nor do three tested delays identify a safety threshold or establish performance between the sampled conditions.

Computational cost alone would give an incomplete account of this timing constraint. T's reported batch-one forward pass on a single-threaded 3.1 GHz x86 CPU had a median of 0.18 ms and a 95th percentile of 0.24 ms over 10,000 warm-start inferences. These measurements exclude sensing, communication, and actuation. They support computational plausibility at 20 Hz on that machine, while leaving end-to-end latency unmeasured.

The evidence is limited to four training runs, reused test scenarios, and one simulator with simplified sensing and nonreactive obstacles. There is no cross-engine, hardware, hardware-in-the-loop, or field evaluation. No externally published baseline was reproduced, and optimal history length was not established. These boundaries allow a positive conclusion about the tested temporal-input change without extending it to general navigation superiority or deployment safety.

## Conclusion

Four range scans spanning 150 ms improved simulated local navigation most clearly in crossing-obstacle scenes under matched network capacity and a common 50 ms delay. Increasing delay reduced the same policies' success markedly. The study therefore supports short history as a useful input in these conditions and identifies timely observation-to-action response as an unresolved requirement for broader performance claims.
