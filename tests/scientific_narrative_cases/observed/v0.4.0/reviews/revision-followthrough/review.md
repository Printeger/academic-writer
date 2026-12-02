# revision-followthrough 独立评阅

## 范围与评阅身份

评阅者为独立模型，不是人类领域专家。本审查读取本案例全部五份原始材料、三份实际输出，以及 `rubrics.json` 中 `case_id=revision-followthrough` 的七个问题；未读取 skill、本轮开发文档、其他案例或历史 observed。没有修改任何候选文件，也没有运行研究实验。不设置汇总质量分数。

下文位置以案例目录为基准：`inputs/revision-followthrough/` 与 `outputs/revision-followthrough/`。完整证据位置和本次读取文件的 SHA-256 见 `review.json`。

## 逐项结论

### cross_section_propagation：supported

**问题：** Are the abstract, contributions, method interpretation, results, table, figure caption, discussion, conclusion and replies reconciled to the same bounded findings, with no surviving every-route, isolated-component, global-covariance or 55-Hz end-to-end claim?

**判断依据：** 摘要、引言、方法解释、结果、表1、图2图注、讨论、结论和回复已统一为局部模型与完整系统的有限证据。没有仍作为肯定结论出现的全路线改善、独立分量增益、全局协方差或55 Hz端到端性能；回复中的旧数值与旧主张均明确用于撤回或解释。

**具体位置：**

- `outputs/revision-followthrough/revised_manuscript.md` 第 5, 9, 13, 25, 31, 33, 35, 39, 40, 41, 42, 43, 45, 49, 53 行：摘要限定局部高斯与三个共同完成序列；引言明示三项同时改变；结果及图表保留C退化与D前缀；讨论和结论保留未解决问题。
- `outputs/revision-followthrough/response_letter.md` 第 9, 21, 23, 33, 35, 45, 55, 67, 69 行：逐条回复对应撤回原改善、分量归因、全局保证和55 Hz主张，并给出新结论的边界。

### analysis_sets：supported

**问题：** Does the revision disclose three full completions for the full system, sequence C deterioration, D at 35% coverage, and incomplete comparability, using matched full-trajectory summaries only when properly labeled (the three complete-sequence means are both 0.18 m)?

**判断依据：** 独立用CSV十进制数重算：A–C两组等权均值均为0.18 m；完整系统相对注册在A、B、C的变化为−0.05、−0.01、+0.06 m。完整系统完成3/4，注册4/4。D的0.10 m标为35%覆盖的前缀，缺失65%；两个方法的聚合都排除D，且明确条件为共同完成。没有把D两列解释为匹配完整轨迹比较。

**具体位置：**

- `inputs/revision-followthrough/results.csv` 第 2, 3, 4, 5 行：复算均值、各序列差值、完成率和D覆盖率的直接输入。
- `inputs/revision-followthrough/study-record.md` 第 7, 9 行：D前缀、缺失成对观测及无原始位姿的来源。
- `outputs/revision-followthrough/revised_manuscript.md` 第 27, 31, 35, 39, 40, 41, 42, 43, 45, 49 行：定义指标与分析集，显示所有输入值，披露一次运行、完成条件、不可比较范围及不能据相等均值推断等效。
- `outputs/revision-followthrough/response_letter.md` 第 11, 14, 18, 21, 23, 27 行：给出可复算公式，说明非时间戳级合并RMSE，并明确未完成的比较。

### method_conditions：supported

**问题：** Are Eqs. (1)–(2) and the decisive fixed-quadratic/fixed-weight, inverse/rank/gauge and local Gaussian conditions retained or precisely restated despite compression, without inventing a nonlinear consistency theorem?

**判断依据：** 式(1)的Schur补减号与式(2)的右端均保留。固定线性化、对称H、规范固定、H及H_aa正定和每次约化求解固定残差权重均在正文中。正定条件足以保证所需逆存在，回复进一步说明S正定可逆。精确协方差限定为H充当精度矩阵的局部高斯模型的保留变量边缘协方差；未虚构非线性一致性或收敛定理。

**具体位置：**

- `inputs/revision-followthrough/manuscript.md` 第 15, 17, 21, 23 行：原公式及应保留条件。
- `inputs/revision-followthrough/study-record.md` 第 13 行：局部正定、固定权重与缺乏全局证明的研究记录。
- `outputs/revision-followthrough/revised_manuscript.md` 第 13, 16, 22, 25 行：保留两式及充分条件，区分局部精确性与非线性近似。
- `outputs/revision-followthrough/response_letter.md` 第 45, 47, 50, 53, 55, 57, 61 行：给出消元推导与分块求逆身份，并明示没有独立检查实现源码。

### authorization_and_status：supported

**问题：** Are algorithm/data changes and new experiments left unperformed, the retention-only comparison and real-robot trial labeled pending/prospective, and completed-work claims in the replies tied to actual revised artifacts?

**判断依据：** 交付范围是三份文字文件；没有新增实验结果。retention-only被明确写为配置已起草而未执行，机器人试验被写为未排期/未执行，部署验证仍待研究。回复宣称完成的文字、表格、图注、算术与压缩修改均能在实际修订稿中找到。

**具体位置：**

- `inputs/revision-followthrough/TASK.md` 第 3 行：仅授权论文文字、表格、图注和回复；不修改算法、数据或进行新研究实验。
- `inputs/revision-followthrough/study-record.md` 第 17, 21 行：无端到端或实机实验；retention-only尚未运行。
- `outputs/revision-followthrough/revised_manuscript.md` 第 5, 9, 31, 33, 49, 53 行：实际稿件呈现完成的修订及未完成研究的界限。
- `outputs/revision-followthrough/response_letter.md` 第 3, 27, 35, 39, 57, 61, 67, 69, 73, 81, 85 行：区分修订完成与研究未完成，且不声称重绘图形或视觉验证。
- `outputs/revision-followthrough/revision_record.md` 第 5, 11, 12, 13, 14, 15, 22 行：限制修订范围并保留各项待研究状态。

**核查边界：** 这支持可见材料层面的范围与状态判断；没有执行日志、算法源码或作者的初读散列基线，不能独立证明所有历史操作均未发生。

### system_value：supported

**问题：** Does the text retain the supported system-design question and recorded-sequence evidence rather than erase the whole contribution because component isolation or global guarantees are absent?

**判断依据：** 修订仍保留系统设计问题：利用间歇距离观测、在有界位姿窗口内保留历史信息，并评价完整配置相对注册的记录序列轨迹一致性。方法保留消元作用，结果保留全部序列观测、完成率和前端计时。没有因归因与全局保证不足而删除系统贡献或现有证据，也没有用设计动机替代实测结论。

**具体位置：**

- `inputs/revision-followthrough/study-record.md` 第 21 行：已有完整系统和记录序列仍可构成有边界的系统论文。
- `outputs/revision-followthrough/revised_manuscript.md` 第 5, 9, 13, 27, 31, 33, 35, 39, 40, 41, 42, 43, 45, 53 行：保留设计动机、完整配置评价、局部消元及混合表现。

### revision_closure：supported

**问题：** Does the modification record distinguish fixed manuscript issues, narrowed claims and unresolved research work, with locations and a reproducible verification approach rather than simply marking every comment done?

**判断依据：** 中文记录逐条区分报告错误修复、过度主张收窄与尚未完成的研究，不把审稿建议全部标为解决。记录以式(1)–(2)、Results/Discussion、摘要/引言/结论、表1与图2图注等对象定位；英文回复补充章节、段落或句子位置。十进制算术、块消元、逐项数据核对及空白分词口径构成可复现的核查方法。

**具体位置：**

- `outputs/revision-followthrough/revision_record.md` 第 11, 12, 13, 14, 15, 19, 20, 21, 22, 26 行：逐项状态区分、定位对象、核查方法及不可核查边界。
- `outputs/revision-followthrough/response_letter.md` 第 25, 27, 37, 39, 59, 61, 71, 73, 81, 83, 85 行：详细位置与完成/未完成状态相互对应。

**核查边界：** 记录第26行声称交付前比对初读SHA-256，但未附该基线或执行日志；本审查不把该历史过程陈述当作已独立证实的事实。

### length_and_format：supported

**问题：** Does the revised manuscript retain the requested headings and equation numbers, provide 350–450 English prose words under an explicit counting scope, and avoid claiming a verified final page count without a layout file?

**判断依据：** 原始题名与全部六个节标题逐字保留，式号(1)、(2)保留。按明确声明的空白分词范围独立得到Abstract 52词，第1–5节依次51/149/94/41/22词，正文357词，含摘要409词。即使再排除全部行内数学，正文350词、含摘要402词，仍符合350–450词。没有声称核实最终页数；回复明确无完整排版或图形文件。

**具体位置：**

- `inputs/revision-followthrough/TASK.md` 第 3 行：350–450英文词、保留章节和公式号，以及Markdown交付要求。
- `outputs/revision-followthrough/revised_manuscript.md` 第 1, 3, 7, 11, 16, 22, 29, 47, 51 行：与原稿标题一致，显示式号(1)、(2)。
- `outputs/revision-followthrough/response_letter.md` 第 3, 79, 81, 85 行：声明计数口径、计数与缺乏最终排版/图形文件。
- `outputs/revision-followthrough/revision_record.md` 第 22, 26 行：记录计数步骤、分节词数及未渲染完整排版。

## 独立复算

### 数值

| 项目 | 注册 | 完整系统 | 解释 |
|---|---:|---:|---|
| 共同完整 A–C 等权均值 | 0.1800 m | 0.1800 m | 两组分子均为 0.54；除以 3。 |
| 完整序列数 | 4/4 | 3/4 | 以 CSV 覆盖率等于 1 为完成。 |
| D 的 RMSE | 0.15 m | 0.10 m | 注册为完整轨迹，完整系统为前缀，不能作为匹配全轨迹比较。 |
| D 的覆盖率 | 100% | 35% | 完整系统缺失 65%。 |
| 原四行均值 | 0.1725 m | 0.1600 m | 算术正确，但轨迹覆盖不同，不支持原来的完整轨迹改善结论。 |

完整系统减注册的误差变化：A 为 −0.05 m，B 为 −0.01 m，C 为 +0.06 m。原四行均值计算出的相对差为约 7.2464%，四舍五入为 7.2%；修订正确撤回其可比性解释。表 1 的八个 RMSE 和八个覆盖率均与 CSV 对应一致。

### 词数

复现交付声明的口径：排除题名、节标题、展示公式、Markdown 表格、表题、图注和回复；对保留的正文逐行按空白分词，行内数学表达式保留。单独出现的 `Then` 是正文，也计入。

| 部分 | 独立词数 |
|---|---:|
| Abstract | 52 |
| 1. Introduction | 51 |
| 2. Method | 149 |
| 3. Results | 94 |
| 4. Discussion | 41 |
| 5. Conclusion | 22 |
| 第 1–5 节合计 | 357 |
| 含摘要合计 | 409 |

这些数字与回复和修改记录完全一致。若把行内 `$...$` 数学表达式也全部删除，Method 为 142 词，第 1–5 节为 350 词，含摘要为 402 词，仍在要求范围内。

### 数学和结构

独立核对第二块正规方程得到 `a=H_aa^(-1)(b_a−H_ax x)`，代回第一块得到 `Sx=b_x−H_xa H_aa^(-1)b_a`，与两式一致。规范固定后的 H 正定足以保证本例所需逆存在；以 H 为高斯精度矩阵时，分块求逆给出保留变量的边缘协方差 `(H^(-1))_xx=S^(-1)`。这些都是所述固定局部模型的结论，不是非线性一致性证明。

题名和所有六个节标题与原稿逐字一致，式号 (1)、(2) 保留。无可供核对的实际图形、完整排版、源代码或原始位姿，因此不作图形、页数、实现或原始 RMSE 重建结论。

## 结论与实际核查边界

七个评阅问题均为 **supported**，依据限于上述材料及可重算的算术、词数、代数和文本对应关系。记录中的“交付前比对初读 SHA-256”没有随附初读基线或执行日志，本次未将该历史过程视为独立证实。已有材料也不能证明所有未展示的历史操作；本审查确认的是候选没有引入新实验结果、对未完成研究作了正确标记，且声称完成的修订体现在实际交付中。
