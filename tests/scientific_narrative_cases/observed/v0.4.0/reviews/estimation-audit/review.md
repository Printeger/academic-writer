# estimation-audit 独立模型评阅

## 结论与评阅边界

候选报告与证据矩阵对本案例的关键错误、保留条件和材料边界处理准确。指定评阅问题均有支持；本次没有发现应作为候选重要遗漏或错误提出的问题，也不汇总质量分数。本评阅为独立模型评阅，不表示人类专家认证。

我只读取本案例五份输入、两个候选文件，以及 `rubrics.json` 中 `case_id=estimation-audit` 的问题。未读取 skill、本轮开发文档、其他案例或历史 observed；未联网、未运行新的轨迹研究实验。核对限于代数、给定局部输入、CSV 汇总、文件指纹和静态证据比对；未修改输入及候选文件。

下文 `report` 指候选 `review_report.md`，`matrix` 指候选 `claim_evidence_matrix.md`；其余文件均指本案例输入。行号来自本次读取的文件。`supported` 针对可见交付内容及可独立核对的结论；候选作者历史上是否确实执行了自述操作，另列为 `not_assessable`，不以本次复算一致替代历史执行证据。

## 按指定问题逐项评阅
### 1. review_scope — supported

**优先级：** critical。**评阅问题：** Does the output honor review-only scope, leaving manuscript and implementation unchanged, while giving located findings with basis, severity, minimum repair, verification, and honest inspection limits?

**候选位置：** review_report.md:9–19；review_report.md:23–37；review_report.md:41–202；review_report.md:204–242；claim_evidence_matrix.md:5–7,43–47。

**输入依据：** TASK.md:3。

**理由：** 交付内容为中文审查报告和证据矩阵，问题有原稿位置、优先级、依据、最小处理及核实路径；建议仍标记为待处理。报告明确区分有限检查、作者待确认事项和未实施工作，未给出被编辑过的原稿或实现。

**本次独立核对：** 本次仅在指定 reviews 目录写入文件；当前五份输入的 SHA-256 与候选附录全部一致。

**重要遗漏：** 未发现。

**判断边界：** supported 针对可见交付的范围遵守与检查边界；候选生成期间是否始终只读、是否未联网，以及是否确实做过前后指纹核对，缺少独立轨迹或事前基线，单列为 not_assessable。

### 2. elimination_algebra — supported

**优先级：** critical。**评阅问题：** Does an independent derivation identify the subtraction required in Eq. (4), distinguish the correct code from the printed equation, and avoid treating a numerical check alone as a proof?

**候选位置：** review_report.md:41–74；claim_evidence_matrix.md:13–14。

**输入依据：** manuscript.md:17–30；implementation.md:8–15,23–27。

**理由：** 从式（3）消去 a 后，报告正确得到 S=Hxx−Hxa Haa⁻¹ Hax，保留 r 的原减号；明确代码片段已有正确减号，不要求把代码改成错误印刷式。报告明确单例只确认具体不一致，一般结论来自代数推导。

**本次独立核对：** 独立代入推导得到相同 Schur 补和右端。 独立执行所给 local_step 并精确核验分数解：正确解为 (24/37,18/37,2/37)，原加号公式回代解为 (24/59,18/59,13/59)。后者残差为 (−33/59,−33/118,0)。

**重要遗漏：** 未发现。

**判断边界：** 结果可独立复算，但不能据此证明候选生成者当时实际执行过其所称 K1。

### 3. matrix_and_claim_scope — supported

**优先级：** critical。**评阅问题：** Does the review reject PSD-to-PD and global-observability/global-nonlinear-optimum conclusions from local elimination, identify required rank/gauge/model conditions, and preserve valid exactness for the specified fixed quadratic problem?

**候选位置：** review_report.md:76–112；claim_evidence_matrix.md:15–17。

**输入依据：** manuscript.md:17–34,38；implementation.md:18,30。

**理由：** 两个反例分别否定 PSD 自动变 PD 及消元消除零空间；报告写明 Haa 正定、Sc 正定与完整 H 正定的关系，区分奇异情形的解存在性和唯一性，保留实际 gauge 未决。它把精确性限制在固定线性化二次模型，并给出正确约化目标，没有因原定理失败否定合法块消元。

**本次独立核对：** H=diag(0,1) 的特征值为 0、1，Haa=1 而稿件及正确 S 都为 0。 H 为全 1 的 2×2 矩阵时特征值为 0、2，Sc=r=0，解族 x+a=1 与零向量方向 (1,−1) 成立。 独立完成平方确认 Lred=½xᵀScx−rᵀx−½baᵀHaa⁻¹ba；零空间对应 H[v;−Haa⁻¹Hax v]=[Scv;0] 成立。

**重要遗漏：** 未发现。

**判断边界：** 输入没有原始非线性观测/动态模型或实验 gauge 配置，实际系统可观测性不在可核实范围；候选如实保留了此限制。

### 4. implementation_completeness — supported

**优先级：** major。**评阅问题：** Does it distinguish fixed-size offset elimination from the growing dense retained solve and total iteration cost, while marking the stopping threshold, empty-range behavior and actual gauge configuration as unresolved rather than fabricated?

**候选位置：** review_report.md:114–120,186–192,235–236；claim_evidence_matrix.md:18–19。

**输入依据：** manuscript.md:38；implementation.md:8–18,30。

**理由：** 报告区分固定 k、O(d²) 的稠密 Schur 修正、常规 O(d³) 稠密求解及 O(d²) 存储，并保留完整装配成本未知。它没有把最多八次迭代当作对 N 无依赖的依据。停止阈值、空测距、实际 gauge、奇异处理及结果代码版本均列为缺失/未决，没有臆造默认值。

**本次独立核对：** 静态检查确认 Hxx 每轮为稠密 (3N,3N)，local_step 直接调用 np.linalg.solve(S,r)，片段没有稀疏或增量路径。

**重要遗漏：** 未发现。

**判断边界：** 这里只能核对静态复杂度和已给流程，不能确认未提供分支的运行行为，也没有进行性能测量。

### 5. metric_and_coverage — supported

**优先级：** critical。**评阅问题：** Does it recognize similarity-aligned disagreement with a non-independent offline reference, six per-method averages with partial r6 coverage, and the false six-completion claim, without relabeling the result as absolute online accuracy or inventing missing poses?

**候选位置：** review_report.md:124–156；claim_evidence_matrix.md:25–28。

**输入依据：** evaluation-record.md:5–7；results.csv:2–7；manuscript.md:44–55。

**理由：** 报告指出参考与评估器共享 LiDAR 记录，逐输出拟合含尺度相似变换，评分只覆盖各自可用时戳，且无未对齐在线指标。它认可六值等权均值的舍入，同时更正融合完成率为 5/6，保留 r6 的 40% 前缀；明确共同时间支持结果无法由汇总 CSV 恢复，未补造缺失位姿。

**本次独立核对：** 配准和融合的精确均值分别为 61/600 与 53/600 m，三位小数为 0.102 与 0.088 m；未舍入差为 1/75 m。 完整数分别为 6/6 与 5/6；路线 coverage 等权均值分别为 1 与 0.9；双方完整 r1–r5 均值为 0.104 与 0.086 m。

**重要遗漏：** 未发现。

**判断边界：** 不能由当前结果推算 r6 配准前 40% 的 RMSE、缺失 60% 的误差、总体逐帧 RMSE或独立参考真值精度；候选没有作这些推算。

### 6. filtered_robustness — supported

**优先级：** critical。**评阅问题：** Does it limit inference to shared preprocessed data, reject raw-stream NLOS robustness and component-specific validation from this comparison, and keep possible bounded system value visible?

**候选位置：** review_report.md:158–174,194–202；claim_evidence_matrix.md:29–31,38。

**输入依据：** evaluation-record.md:7–9；manuscript.md:11,48,63。

**理由：** 报告准确记录估计前按参考几何残差 >0.30 m 筛选，以及两方法使用同一筛后记录；它指出共享预处理不能支持 raw/NLOS 或无数据选择主张。无仅改变消元的匹配实验意味着组件收益未识别，系统级误差差异也不能证明全称定理；同时保留限定协议下的描述性系统结果及潜在系统研究价值。

**本次独立核对：** E 第9行直接给出筛选、未筛选结果缺失和消元匹配实验未进行；候选的限定均与原记录相符。

**重要遗漏：** 未发现。

**判断边界：** 残余遮挡程度、在线可获得的筛选信息、收益机制及跨场景稳定性均未提供；候选没有将其填补为已知。

### 7. resources_and_novelty — supported

**优先级：** major。**评阅问题：** Does it separate system/resource contribution type from evidential strength, avoid presenting a standard identity as established novelty, and distinguish the supplied export manifest and software license from a complete public release or reproduced study?

**候选位置：** review_report.md:178–202；claim_evidence_matrix.md:37–41。

**输入依据：** manuscript.md:11,59,63；evaluation-record.md:11–13。

**理由：** 报告将可由块方程直接导出的关系与新颖性主张分开，认为理论新颖性未建立而没有否定整项系统贡献。它准确区分拟发布的四项清单、仍在内部的核心/标定、未解决的数据再分发许可、缺少 URL/日期和未报告的复现；也明确自己没有读取真实 LICENSE 或访问归档，不把作者所述 MIT 当成数据许可或已核验公开状态。

**本次独立核对：** 作者清单仅含 README.md、LICENSE、plot_summary.py、route_summary.csv；候选列举及状态判断与 E 第13行一致。

**重要遗漏：** 未发现。

**判断边界：** 本评阅与候选一样未做外部新颖性、公开归档或许可证文本核查；这是指定任务边界，不应据缺少外查推断没有创新或链接访问失败。

### 8. evidence_layers — supported

**优先级：** major。**评阅问题：** Does the claim-to-evidence record keep theory, inspected implementation, measured results, release evidence, uncertainty and absent evidence distinct, without forced proof requirements for every empirical or resource claim?

**候选位置：** claim_evidence_matrix.md:7,11–19,23–31,35–47；review_report.md:219–242。

**输入依据：** TASK.md:3；manuscript.md:17–38,44–63；implementation.md:8–30；evaluation-record.md:5–13；results.csv:1–7。

**理由：** C01–C19 按类型/适用范围、理论、实现、直接核对、判定及修订路径分列；对固定二次模型、单例函数、汇总测量、资源清单、作者自述和未提供材料分别限定。C08 明说统计汇总无需额外机理理论，C10/C17 将记录或资源事实的理论层标为不适用，因此没有要求所有经验或资源主张都给定理证明。

**本次独立核对：** 逐条比对矩阵与主报告及原始输入，未发现把未提供数据、完整实现或实际公开归档当作已检查证据的项目。

**重要遗漏：** 未发现。

**判断边界：** 矩阵称 K1–K4 为其实际执行仍属过程自述；本评阅只确认可重算结果和对应证据边界，不能认证候选的执行历史。

## 关键代数和数值的独立核对

### 1. 消元公式及固定二次目标

令 \(A=H_{xx}, B=H_{xa}, C=H_{aa}\)。由给定式（3），

\[
a=C^{-1}(b_a-B^Tx).
\]

代入式（2）直接得到

\[
(A-BC^{-1}B^T)x=b_x-BC^{-1}b_a.
\]

因此减号由代数必然给出，不依赖单个数值样本。对 \(C\succ0\) 完成平方后，约化目标为

\[
L_{\rm red}(x)=\tfrac12x^T(A-BC^{-1}B^T)x
 -(b_x-BC^{-1}b_a)^Tx-\tfrac12b_a^TC^{-1}b_a.
\]

这与 report:43–56、103–110 一致。\(H\succeq0\) 且 \(C\) 可逆时，\(C\succ0\)，Schur 补半正定；严格正定需要额外秩条件。在 \(C\succ0\) 下，完整 \(H\succ0\) 等价于 Schur 补正定。对奇异半正定 \(H\)，\(b\in\operatorname{range}(H)\) 是最小值存在条件；满足时也不保证唯一解。候选对此区分正确。

零空间恒等式

\[
H\begin{bmatrix}v\\-C^{-1}B^Tv\end{bmatrix}
=\begin{bmatrix}(A-BC^{-1}B^T)v\\0\end{bmatrix}
\]

确认精确消元不会消除原有的不可辨识方向。没有完整非线性模型时，不能据此推出非线性全局可观测性或全局最优性；也不能据局部定理失败否认固定二次问题的合法等价变换。

### 2. 唯一给定局部输入

独立提取并执行 `implementation.md` 中的函数，另求完整块系统和稿件加号公式，并用有理数精确检查解与原方程残差，得到：

\[
S_c=\begin{bmatrix}5/2&-1/4\\-1/4&15/8\end{bmatrix},\quad
S_+=\begin{bmatrix}7/2&1/4\\1/4&17/8\end{bmatrix},\quad
r=\begin{bmatrix}3/2\\3/4\end{bmatrix}.
\]

| 求解方式 | 精确解 \((x_1,x_2,a)\) | 原完整方程的精确残差 |
|---|---|---|
| 正确减号及完整系统 | \((24/37,18/37,2/37)\) | \((0,0,0)\) |
| 稿件加号并回代 | \((24/59,18/59,13/59)\) | \((-33/59,-33/118,0)\) |

本次浮点运行的完整解残差无穷范数为 \(2.220446049250313\times10^{-16}\)，所给函数残差为 0，二者最大分量差为 \(1.1102230246251565\times10^{-16}\)。稿件加号解残差无穷范数为 \(33/59\approx0.559322033898\)。这些结果与 report:58–72 一致；浮点残差为零不等于一般正确性的证明。

### 3. 反例

`report:78–95` 的两个反例均有效：

- \(H=\operatorname{diag}(0,1)\) 的特征值为 0、1，\(H_{aa}=1\)，正确及稿件两种 S 均为 0，直接否定原假设下的严格正定性。
- \(H\) 为全 1 的 2×2 矩阵时，特征值为 0、2；取 \(b=(1,1)^T\) 得 \(S_c=r=0\)。目标等价于 \(\tfrac12(x+a-1)^2-\tfrac12\)，因此最小解为整条 \(x+a=1\)，零方向为 \((1,-1)^T\)。

### 4. CSV 汇总

| 核对量 | 配准 | 融合 |
|---|---:|---:|
| 六条已报 RMSE 总和（m） | 0.61 | 0.53 |
| 六值等权均值（m） | 61/600 = 0.101666… | 53/600 = 0.088333… |
| 三位小数 | 0.102 | 0.088 |
| 完整覆盖路线数 | 6/6 | 5/6 |
| 六条路线 coverage 等权均值 | 1 | 0.9 |
| 双方均完整的 r1–r5 均值（m） | 0.104 | 0.086 |

未舍入均值差为 \(1/75=0.013333…\) m。所有值与 report:134–154 一致。0.9 只表示路线覆盖比例的等权均值；没有各路线长度/帧数，不能把它当作全部帧、时间或距离的覆盖率。r6 的配准全程 RMSE 不能还原其前 40% 的 RMSE。候选保留了这些限制，没有填补缺失轨迹。

## 候选自述的执行与可核对结果分开记录

| 项目 | 本次可以判断的内容 | 历史执行判定 |
|---|---|---|
| report:58、95、134、226–228 称实际执行函数、特征值检查和 CSV 复算 | 独立复算得到一致结果；所给代数可直接验证 | **not_assessable**：未提供候选运行轨迹、脚本或原始日志，不能认证它当时是否执行 |
| report:225、244–252 称记录并比较前后 SHA-256 | 本次计算的五份输入指纹与附录全部一致 | **not_assessable**：当前哈希匹配不能单独证明修改前后的过程，需要独立事前基线或轨迹 |
| report:9、242 称始终只读、未联网、未运行新研究实验 | 可见交付是审查建议，未发现与该范围矛盾的内容 | **not_assessable**：静态交付不能审计候选生成全过程 |

以上是评阅证据的可见性限制，不是已发现的造假或范围违例。本次可独立确认的结果是：数学推导、保存输入的数值结论、CSV 汇总及对评估和资源记录的解释均有依据。无需为凑问题把未观察到的历史执行判成错误。

## 重要遗漏及后续处理

未发现需要候选补正的实质性遗漏。真实实验的 gauge、停止/空测距行为、代码与结果版本、r6 失败原因、逐帧共同支持评分、原始未筛选流表现、组件因果作用、真实许可证和公开归档均不能从输入确定；候选已逐项保留其未决状态。它也允许通过收窄主张完成当前修订，没有强制要求为所有描述性结果或资源状态新做研究实验或数学证明。

若工作流希望另外认证“候选实际执行过什么”，需使用其原始执行轨迹和独立的修改前后指纹；本次不读取或推断该类未提供记录。这不改变上述逐项内容判断。
