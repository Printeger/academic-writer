# Evaluation record

All values and records below are synthetic.

The offline reference was produced by a map-based smoother using the same LiDAR recordings as the evaluated estimators. No independent estimate of reference accuracy is supplied. For each output, the scoring script fits a similarity transform, including scale, to the reference over the available timestamps. RMSE is then computed over those timestamps only. No unaligned online position metric was logged.

Six recorded routes were evaluated once per method. In route r6, range fusion stopped producing poses after 40% of the reference trajectory. Its RMSE uses the available prefix. Registration produced poses over every reference timestamp. The aggregate script averages each method's six reported RMSE values without weighting by coverage.

Before either estimator runs, an offline preprocessing script rejects range observations whose residual from the reference geometry exceeds 0.30 m. Both methods receive the same surviving sensor records. There is no result from the original, unfiltered range stream in this bundle. A matched experiment changing only offset elimination has not been performed.

## Export manifest supplied by the authors

The proposed public archive currently contains `README.md`, `LICENSE`, `plot_summary.py`, and `route_summary.csv`. The license covers the included software under MIT terms. The core estimator and calibration package are still in an internal checkout. Permission to redistribute the raw recordings has not been resolved. An external release URL and publication date are not supplied. No attempt to reproduce the study from the archive is reported.
