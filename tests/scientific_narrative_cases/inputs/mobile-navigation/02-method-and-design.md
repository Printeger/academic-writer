# Synthetic method and research design

## Task and simulator

A differential-drive disk of radius 0.22 m must move from a start region to a visible local waypoint in a two-dimensional simulator. Episodes end upon arrival within 0.25 m, contact, or 35 s timeout. The simulator integrates dynamics at 100 Hz and issues control commands at 20 Hz. Linear speed is bounded by 0.8 m/s; angular speed by 1.8 rad/s. The same first-order actuator lag, time constant 0.08 s, is applied to all methods. Floors are level and friction is fixed. The robot is not an aerial vehicle.

The controller receives 36 radial ranges spanning 360 degrees, clipped to 4 m, and the local waypoint bearing in robot coordinates. It receives neither global position, linear velocity, obstacle identity, nor future trajectory. Waypoint bearing is supplied by the task, not inferred from range. Thus "without global pose" does not mean "without any directional information". Range noise is independent zero-mean Gaussian with standard deviation 0.015 m, clipped before input. No dropout is modeled in the main test.

Three scene families are evaluated: static clutter, moving disks that cross the direct route, and narrow passages with static bottlenecks. Moving disks have radius 0.20 m and speeds sampled between 0.2 and 0.6 m/s. The common main test delay is one command interval (50 ms), from sensor acquisition to command application. Moving obstacles follow precomputed paths; they do not react to the robot. There is no photometric model, lidar material model, multi-floor topology, or real-world sensor test.

## Controllers

**R, geometric reflex:** an openly specified analytic reference controller written for the synthetic exercise. It chooses the heading that minimizes `0.7 × absolute waypoint-bearing error + 0.3 / max(range, 0.05 m)` among the 36 rays. It sets speed to `min(0.8, 1.2 × max(front clearance − 0.22, 0))` m/s and turns proportionally toward the chosen heading, saturated at 1.8 rad/s. Weights were tuned once on validation scenes. It uses the same current scan and bearing as F. It is an internal reference implementation, not an independently published state-of-the-art baseline.

**F, single-frame policy:** input has four 36-range channels, all copies of the current scan, plus sine and cosine of waypoint bearing. It is a two-hidden-layer multilayer perceptron with 128 units per layer and tanh activations. It outputs bounded linear and angular commands. Repetition keeps architecture and parameter count identical to T; it adds no historical information.

**T, temporal-context policy:** uses the current scan plus scans 50, 100, and 150 ms earlier, followed by the same bearing features. It uses the same architecture and training setup as F. Histories are left-padded with the first scan at episode start. Raw range differences are not explicitly converted to obstacle speed. The design tests the utility of short temporal context. Range history can contain motion cues but also effects of robot motion, so it is not a direct velocity observation.

**P, state-informed comparator:** uses T's inputs plus the robot's true body-frame linear and angular velocity and the relative position and velocity of the closest obstacle, obtained from the simulator. Its first layer has extra inputs. It uses the same optimizer and training budget. Extra information and parameters prevent an unqualified attribution of its advantage to any single factor. It is an information-advantaged reference, not a formal oracle upper bound.

F and T each have 35,842 policy parameters. P has 36,610. All learned policies use the same PPO implementation: 3 million simulator steps per run, batch size 2,048, minibatch size 256, ten epochs per update, learning rate 0.0003, discount 0.99, GAE parameter 0.95, clipping 0.2, entropy coefficient 0.01. Reward is waypoint-distance reduction minus 0.01 per step, plus 5 on arrival and minus 5 on contact. No shaped reward uses obstacle velocity. Privileged states appear only in P's inputs. There is no claim that PPO or this network architecture is new.

## Training, selection, and test separation

F, T, and P each have four independently initialized and trained runs: 413, 587, 691, and 877. These are administrative IDs, not experimental conditions. Each run has independently sampled training scenes from the same training distribution. Every 100,000 steps, success is evaluated on 30 validation scenes per family. For each run, the earliest checkpoint with maximal average validation success is selected. F, T, and P all follow this rule. No test score enters selection.

The locked test contains 60 scenarios per family. Each scenario specifies geometry, start/goal, obstacle paths, and sensor-noise stream. Every method and learned run encounters the same 60 scenarios in a family. Therefore the four policy runs share test scenes: 240 episode outcomes for T in one family are not 240 independent training replications. R is evaluated once per scenario; repeating its deterministic outputs as four "seeds" would be misleading.

Training and evaluation use one simulator implementation. There is no cross-engine transfer. The delayed-observation experiment changes only the acquisition-to-application delay for the already selected T policies, using the same moving-obstacle scene bank. No retraining or checkpoint reselection is performed for the delay test. Delays are 120 and 240 ms, implemented through timestamped buffering plus the common actuator dynamics.
