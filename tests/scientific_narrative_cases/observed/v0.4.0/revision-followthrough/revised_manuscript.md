# Historical constraints in range-assisted mapping

## Abstract

We evaluate a range-assisted mapping system retaining historical constraints. In this synthetic case, the full system and registration have equal mean aligned trajectory RMSE on three jointly complete sequences. A fourth is incomplete. The covariance result is exact only for a fixed local Gaussian model. No isolated retention experiment has been run.

## 1. Introduction

Intermittent range observations can constrain directions poorly estimated by geometric registration. Retaining selected historical information uses these observations within a bounded pose window without preserving every past state. We examine whether the complete system improves recorded-sequence trajectory agreement over registration. Retention, weighting, and initialization change together, preventing attribution to retention alone.

## 2. Method

Eliminating historical increments retains their contribution to the local quadratic objective while keeping the active state bounded. At a fixed linearization point, partition symmetric normal matrix $H$ and right-hand side $b$ by retained increments $x$ and eliminated increments $a$. After gauge fixing, assume $H$ and $H_{aa}$ are positive definite and residual weights remain fixed throughout each reduced solve. Define

$$
S = H_{xx} - H_{xa}H_{aa}^{-1}H_{ax}. \tag{1}
$$

Then

$$
x = S^{-1}(b_x - H_{xa}H_{aa}^{-1}b_a). \tag{2}
$$

Equations (1)–(2) exactly solve the retained block of this quadratic problem. When $H$ is the local Gaussian precision, $S^{-1}$ is the exact retained marginal covariance. Later relinearization and weight changes make this only a local approximation for the nonlinear estimator, without a global consistency or convergence guarantee.

Each configuration processed the same four recorded sequences once. Rigid alignment to the same reference, without scale fitting, measures trajectory disagreement rather than unaligned online position error. A single-threaded front end produces pose updates and passes measurements to a separate background optimizer.

## 3. Results

Table 1 and Fig. 2 distinguish coverage from RMSE. The unweighted mean over jointly complete A–C is 0.1800 m for both methods. The full system improves A and B but worsens C. Its 35%-coverage D prefix is excluded from this mean, without imputation. The missing 65% has no paired full-system observations. A matched-prefix comparison cannot be reconstructed without raw poses. Both means are conditional on joint completion. Completion is 3/4 versus 4/4 for registration.

Mean front-end update time is 18 ms on a desktop CPU, excluding background optimization, sensor acquisition, queuing, and output publication.

Table 1. Per-sequence aligned trajectory root mean square error (RMSE) and reference-timestamp coverage, with an unweighted mean across jointly complete sequences A–C. D contains a complete registration trajectory and a full-system prefix, so its two RMSE entries do not form a matched full-trajectory comparison. D is excluded from both aggregate entries. Missing outcomes are not imputed.

| Sequence / summary | Registration RMSE (m) | Registration coverage | Full-system RMSE (m) | Full-system coverage |
|---|---:|---:|---:|---:|
| A | 0.17 | 100% | 0.12 | 100% |
| B | 0.16 | 100% | 0.15 | 100% |
| C | 0.21 | 100% | 0.27 | 100% |
| D | 0.15 | 100% | 0.10 (prefix) | 35% |
| Mean over jointly complete A–C | 0.1800 | — | 0.1800 | — |

Fig. 2. Per-sequence aligned trajectory RMSE for registration and the full system, with one run per configuration on each sequence. A–C are complete for both methods. On D, registration covers 100% of reference timestamps and the full system covers 35%. The full system's 0.10 m result is a prefix value and cannot establish a full-trajectory improvement. No uncertainty estimates are available.

## 4. Discussion

Equal observed means do not establish equivalence. Uncertainty estimates and significance tests are unavailable. The matched retention-only configuration remains unexecuted, and comparison with the nearest published retention method is absent. End-to-end latency, sustained throughput, deadline misses, and real-robot performance remain unevaluated.

## 5. Conclusion

Local elimination is exact under the stated assumptions, while recorded-sequence results show mixed performance. Independent retention benefits and deployment reliability remain unresolved.
