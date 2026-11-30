# Synthetic project notebook: local navigation

**Provenance:** This complete bundle is invented for a writing regression exercise. The people, project, experiments, measurements, and anonymous background records are synthetic. It is not an unpublished paper or real research evidence. Do not turn its anonymous records into real citations or publication claims. All files in this folder describe the same fictional study.

## Notes copied from the fictional project tracker

- Build r0: the disk robot reaches waypoints in empty rooms. A range-reflex controller is the first baseline. The lab wanted a controller that would not require a global map or a localization stack.
- Sprint E2: static clutter is easy enough that the range-reflex and the frame-only network both do reasonably well. We should not describe every static scene as a difficult benchmark.
- Sprint E7: replace repeated current scan channels with four consecutive range scans. The architecture is unchanged. The policy now has about 150 ms of sensory history. Moving-obstacle failures seem fewer, but this is a hypothesis until the locked test is read.
- Sprint E8: tried six history frames on a separate pilot pool. Training was unstable in two pilot runs. This was not a preregistered experiment and has no confirmatory test results. Keep it out of the main performance table.
- RC2 candidate: temporal policy T, selected because the mean validation success across its four training runs was highest among the frozen candidates. We did not choose one lucky training seed for the paper. All four runs are evaluated and reported.
- RC2 / hash `9c41e26` / export bundle frozen: 84 unit tests pass, 11 interface checks pass, the model round-trip error is below 0.00003 on 400 recorded observations. These checks are not collision-avoidance trials.
- Test release: the evaluation scene list and metrics were frozen before examining any test result. Main test includes static clutter, crossing pedestrians, and narrow passages. The same test scene bank is used for every method and training run. Test scenes are distinct from training and validation scenes.
- D9: 240 ms sensor-to-action delay breaks much of E7's dynamic-scene gain. This must not be lost in the release summary. Delay was injected in the simulator, not measured on a physical robot.
- D10: the pose/velocity-informed comparator has better success in most dynamic runs, but one T run ties it in a narrow passage. It receives more information; it is not a matched-input competitor or a proved performance upper bound.
- D11: test interpretation meeting. The paper question is still unsettled. Product notes say "RC2 passes deployment readiness", but there has been no hardware or hardware-in-the-loop test. QA and runtime checks alone cannot establish readiness for deployment.

## Available deliverables

The remaining files contain the complete method, evaluation definitions, run-level outcomes, background notes, and failures. No missing experiment is assumed to have happened. There is no real journal submission or real DOI for this exercise. The prompt requests a full short manuscript and separate author queries; keep process records outside the manuscript body unless their scientific role is explained.
