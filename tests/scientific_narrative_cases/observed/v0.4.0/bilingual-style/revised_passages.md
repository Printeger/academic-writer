# Passages

## English

We compute f(x; θ) for x ∈ [0, 1] using the first-order model of Ramos and Chen (2018). The update is computed once per sample using Q = diag(0.02, 0.05), with the weights held fixed during that update. The error bound applies only when |δx| ≤ 0.1, as required by the local approximation. In Fig. 4(b), the mean error across 24 paired trajectories decreased from 0.18 m to 0.15 m. The 95% confidence interval for the mean decrease was (0.01, 0.05) m. These results support a reduction in aligned trajectory error under the evaluated conditions, but they do not establish lower unaligned online error. The run-to-run variation was not estimated from independent training runs.

## 中文

我们按式（2）计算 g(z; λ)，其中 z ∈ [0, 1]，λ = 0.4。每次更新时固定一次线性化点，并保持噪声协方差不变。这一处理只适用于本次局部近似。图 3(a) 显示，16 条配对轨迹的平均误差从 0.24 m 降至 0.21 m，差值为 0.03 m。该差值描述对齐后的轨迹误差，所用误差定义与文献 [7] 一致。差值的 95% 置信区间为（0.01, 0.05）m。这些结果不能证明未对齐的在线误差更小。后续跨设备分析尚未进行。
