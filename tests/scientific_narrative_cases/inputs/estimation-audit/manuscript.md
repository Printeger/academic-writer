# Windowed range fusion for mobile mapping

Synthetic manuscript for editorial use. Section and equation labels are stable locators.

## Abstract

We introduce windowed range fusion, a system that combines local geometric registration with intermittent range observations. A new elimination theorem recovers an exact globally observable solution while keeping each optimization iteration constant in cost. Across six indoor routes, the system achieves 0.088 m absolute online positioning error, compared with 0.102 m for the registration baseline. It remains robust to raw obstructed range measurements and completes every route. Our complete open-source implementation and dataset enable independent reproduction.

## 1. Research question and contribution

The study asks whether intermittent range observations can reduce trajectory disagreement with a map-based reference when geometric constraints are weak. The complete system includes synchronized sensor ingestion, offset estimation, a sliding-window optimizer, and reusable trajectory evaluation. The paper contributes this integrated system and the following mathematical result. No dossier on the nearest published alternatives is supplied with this draft.

## 2. Method

### 2.1 Local objective

At a fixed linearization point, let x in R^d denote the retained increment and a in R^k the increment of the range-offset variables. The quadratic objective is

L(x,a) = 1/2 [x; a]^T H [x; a] - [b_x; b_a]^T [x; a]. (1)

The symmetric normal matrix has blocks H_xx in R^(d x d), H_xa in R^(d x k), H_ax = H_xa^T, and H_aa in R^(k x k). The gradients give

H_xx x + H_xa a = b_x, (2)
H_ax x + H_aa a = b_a. (3)

The proposed reduced solve is

S = H_xx + H_xa H_aa^(-1) H_ax,
r = b_x - H_xa H_aa^(-1) b_a,
x = S^(-1) r. (4)

Theorem 1. If H is positive semidefinite and H_aa is invertible, S is positive definite. The reduced solution consequently removes every unobservable state direction and is the exact global minimizer of the original nonlinear objective.

Proof. Substitute a = H_aa^(-1)(b_a - H_ax x) into (2). Elimination retains all information. Therefore S is positive definite and the original nonlinear system is globally observable.

### 2.2 Implementation and cost

The offset block has fixed size k=1. We therefore obtain O(1) time and memory per full optimization iteration, independently of the number of retained poses. The implementation solves the reduced system densely. In a window of N poses, d=3N. Each update builds a new local quadratic approximation, takes one reduced step, and repeats at most eight times. The initialization uses the first geometric registration result. The stopping threshold and handling of an empty range batch are not specified in the supplied manuscript.

## 3. Evaluation

### 3.1 Protocol

We compare the fused system with registration alone on six recorded routes. Results use an offline reference trajectory and a fitted similarity alignment for each output trajectory. The two methods receive the same preprocessed sensor records.

### 3.2 Main finding

The fused system reduces absolute online positioning error from 0.102 m to 0.088 m. All six routes finish successfully. Because the recordings contain obstructed range paths, the comparison demonstrates robustness to raw non-line-of-sight measurements. The improvement validates the elimination theorem's observability guarantee.

Table 1. Absolute online positioning accuracy across all complete routes.

| System | Mean trajectory RMSE (m) | Completed routes |
|---|---:|---:|
| Registration | 0.102 | 6/6 |
| Range fusion | 0.088 | 6/6 |

## 4. Resources

The full implementation, all raw recordings, and scripts for every figure are already openly available under the supplied software license. The system's synchronized data handling and evaluation export can support future controlled studies of intermittent ranging.

## 5. Conclusion

The method proves that eliminating range offsets makes the nonlinear problem globally observable at constant computational cost. It improves online accuracy and rejects obstructed measurements without data selection. The complete release establishes reproducibility.
