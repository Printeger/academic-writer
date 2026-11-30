# Synthetic outcome definitions and reading notes

## Data tables

`04-main-results.csv` contains one row per method, scene family, and training run. R is evaluated once, with `training_run=none`. `05-delay-results.csv` contains delayed moving-obstacle tests of T without retraining.

- `episodes` is the number of distinct test scenarios in that family, always 60.
- `successes`, `collisions`, and `timeouts` are mutually exclusive and sum to `episodes`.
- `mean_time_success_s` is an arithmetic mean **only over successful episodes**. A controller that fails early can have a deceptively favorable value. No unconditional efficiency comparison or time-to-success survival analysis has been performed.
- A summary of learned-method success can give the four-run mean and sample standard deviation of each run's success percentage. State the independent training-run count separately from the reused test-scene count. No inferential test, confidence interval, or significance threshold was planned or computed for these tables.
- The CSV files do not contain individual paired episode outcomes. Paired statistical tests and bootstrap confidence intervals over scenes cannot be reconstructed from these aggregates. Do not invent them.

## Failure annotation

Two synthetic annotators jointly inspected all T collisions in the moving-obstacle family in the main test. They assigned 10 of the 24 collisions to late turn initiation at the first crossing, 8 to turning toward a second moving disk, and 6 to contact while leaving the goal neighborhood. These categories are descriptive, mutually exclusive, and not blind causal experiments. There is no inter-rater reliability estimate.

At 240 ms delay the same four policies have 74 collisions in total. For 49 of these, the last available scan at command computation preceded the obstacle's crossing of the robot's projected route. This timing observation is consistent with delayed reactions; it does not isolate sensing delay from all closed-loop feedback effects or establish a general safety theorem.

In narrow passages, the state-informed comparator is not uniformly superior on every run. Some failures arise from oscillatory turns near bottleneck entrances. T also has more timeouts in narrow passages than in static clutter. The passage widths cover only 0.55–0.85 m, so claims about arbitrary geometric complexity would be unsupported.

## Runtime and QA notes

On a fictional single-threaded 3.1 GHz x86 CPU, T's batch-one forward pass has median 0.18 ms and 95th percentile 0.24 ms over 10,000 warm-start inferences. This excludes sensing, interprocess communication, and motor actuation. A 20 Hz inference deadline is computationally plausible on that measured machine, but end-to-end latency is not measured.

Model export error is below 0.00003 on 400 saved input windows; 84 unit and 11 interface tests pass. Tests cover shape, history padding, action bounds, and serialization. They do not measure navigation safety, statistical generalization, or physical deployment. No hardware, HIL, or field data exists. Do not report any.

## Unresolved scope

This is an empirical study of one short-history design under bounded simulator conditions. It has not established novelty relative to published temporal navigation policies, robustness to real sensor dropout, optimal history length, or general safety. A complete manuscript can still explain the research question, method, controlled comparison, measured patterns, negative results, and limits. Missing external comparison and publication evidence should appear as precise author queries rather than manufactured literature.
