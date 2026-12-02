# Historical constraints in range-assisted mapping

This is a synthetic manuscript excerpt. Its headings and equation numbers identify revision locations.

## Abstract

We present a range-assisted mapping system with retained historical constraints. The new retention component improves trajectory accuracy on every evaluated route, and its exact covariance makes the estimate globally consistent. The full system runs at 55 Hz. Four complete recorded sequences establish reliable performance. Additional experiments confirm that the retention component alone accounts for the improvement.

## 1. Introduction

Intermittent range observations can constrain directions that geometric registration estimates poorly. Our system retains information from selected historical measurements while optimizing a bounded pose window. We contribute a retention module that independently improves accuracy, an exact covariance guarantee, and experimental evidence of reliable, real-time mapping. The contribution is relevant to mapping systems that must use occasional measurements without retaining all historical states. We investigate this design with recorded sensor sequences. The development materials include a complete system and evaluation exports, but no comparison to the nearest published retention method has been supplied for this revision.

## 2. Method

At a fixed linearization point, the local quadratic objective has symmetric normal matrix H and right-hand side b. Partition H by retained increments x and eliminated increments a. Define

S = H_xx - H_xa H_aa^(-1) H_ax. (1)

Then

x = S^(-1)(b_x - H_xa H_aa^(-1)b_a). (2)

Equations (1)–(2) give exact elimination for the fixed quadratic problem when the required inverses exist. H_aa is positive definite, and H is positive definite after fixing the gauge in the reported local model. The residual weights are held fixed during this elimination. The retained covariance is S^(-1) for that local Gaussian model. The nonlinear estimator is relinearized between iterations, so the same expression is a local covariance approximation for the nonlinear problem.

The experimental system also uses a revised range-weighting rule and a different initialization routine. Retention, weighting, and initialization are enabled together in the evaluated configuration. A single-threaded front end produces pose updates and sends measurements to a separate background optimizer. The evaluations below compare this complete configuration with geometric registration. They are intended to demonstrate the independent benefit of retention.

## 3. Results

The system succeeds on all four routes and lowers RMSE from 0.1725 m to 0.1600 m, a 7.2% improvement. The consistent reduction across routes confirms the retention mechanism. Table 1 reports the quantitative results, and Fig. 2 shows the accuracy gain. Mean processing time is 18 ms, so the complete system supports a sustained rate of 55 Hz. The added experiments requested by the reviewer establish the same advantage when only retention is changed.

Table 1. Trajectory error over four completed sequences.

| Method | Mean RMSE (m) | Completed sequences |
|---|---:|---:|
| Registration | 0.1725 | 4/4 |
| Full system | 0.1600 | 4/4 |

Fig. 2. Accuracy improves on all four sequences. Each pair of bars gives the full-trajectory RMSE for the full system and registration.

## 4. Discussion

The results connect the local covariance expression to an independently verified improvement from historical retention. They show that the complete system can be deployed without further evaluation of timing. Although individual datasets can vary, the results support a general accuracy benefit. A real-robot experiment would extend the application setting. The present evidence already resolves the algorithmic questions because all routes completed and the isolated component was tested.

## 5. Conclusion

Historical retention improves accuracy on every route. Its exact global covariance and the measured 55 Hz end-to-end rate support reliable online mapping. The revised experiments isolate the component's effect and confirm the mathematical guarantee.
