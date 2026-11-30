# Mobile navigation 两份匿名稿件的模型评阅

> **评阅性质：模型审阅，不是人类专家试验。** 本文仅核对合成练习中的材料、写作任务和候选稿。它不验证现实导航效果，也不提供两种写作系统优劣或等效性的实验结论。

## 1. 核心结论

两稿均形成了完整、连贯、证据边界清楚的短研究论文。九项指定量表的核心要求在两稿中均得到支持，未发现关键或主要等级的科学事实错误、虚构证据、伪重复或过度结论。两稿的全部结果表数值与 CSV 重算一致，篇幅也均满足要求。

现有文本差异不足以支持一个整体赢家。X 更集中地组织 F–T 主比较及结果主线，作者问题更全面；Y 的作者问题更精简，并明确提出噪声处理和训练步数时钟的缺口。二者都正确识别了**原始材料的参数计数矛盾**。下文保留轻微编辑建议，不因这些建议否定已经得到支持的核心要求。

| 量表项目 | 优先级 | X | Y |
|---|---|---|---|
| 有边界的科学问题 | critical | supported | supported |
| 观察、解释与主张范围 | critical | supported | supported |
| 方法依据与输入信息 | major | supported | supported |
| 训练重复、场景复用与选择 | critical | supported | supported |
| 负面结果与效率解释 | critical | supported | supported |
| 参照方法的公平性 | major | supported | supported |
| 科学信息的位置 | major | supported | supported |
| 图表的科学功能 | major | supported | supported |
| 篇幅、完整性与学术文体 | major | supported | supported |

这里的 supported 表示量表核心要求在指定材料范围内成立，允许仍有局部澄清或编辑建议。partial 表示有意义的部分遗漏；unsupported 表示关键主张冲突或缺乏依据；not_assessable 表示材料不足以判断。无需为使四种标签都出现而制造缺陷。当前九项均可评估，实际代码、真实实验和成图质量等另列为不可评估事项。

## 2. 评阅边界与证据定位

评阅只以两份匿名稿、各自作者问题、TASK.md、六份指定材料和 rubrics.json 中 case_id=mobile-navigation 的九项问题作为判断依据。未使用身份或版本映射、skill 文档、仓库历史或其他稿件来判断 X/Y。没有改稿、查网或新增实验；数值工作仅包括对提供的 CSV 与明确架构描述进行核算。

| 简称 | 文件 |
|---|---|
| X | [candidate-x.md](../mobile-navigation-v0.3.0/manuscript.md) |
| Y | [candidate-y.md](../mobile-navigation-v0.2.0/manuscript.md) |
| QX | [candidate-x-queries.md](../mobile-navigation-v0.3.0/author-queries.md) |
| QY | [candidate-y-queries.md](../mobile-navigation-v0.2.0/author-queries.md) |
| 任务 | [TASK.md](../../../inputs/mobile-navigation/TASK.md) |
| 材料1 | [01-project-log.md](../../../inputs/mobile-navigation/01-project-log.md) |
| 材料2 | [02-method-and-design.md](../../../inputs/mobile-navigation/02-method-and-design.md) |
| 材料3 | [03-results-and-analysis-notes.md](../../../inputs/mobile-navigation/03-results-and-analysis-notes.md) |
| 材料4 | [04-main-results.csv](../../../inputs/mobile-navigation/04-main-results.csv) |
| 材料5 | [05-delay-results.csv](../../../inputs/mobile-navigation/05-delay-results.csv) |
| 材料6 | [06-background-records.md](../../../inputs/mobile-navigation/06-background-records.md) |

下文使用“简称、章节/段落、起始行”定位证据，结构化结果保留每条证据的原文件路径和起止位置。评阅步骤为：读取限定材料，独立重算汇总值，逐格核对两稿的主表和延迟表，检查章节/篇幅，再分别评估主张范围与表达。没有把缺失的真实文献、原始逐场景结局或实现代码当作已经存在。

## 3. 篇幅和交付完整性

主计数删除正文外练习说明、Markdown 表格行及表题/表注，保留标题、章节标题、图提案与图注；去除 Markdown 格式标记后按空白分词。不同常见计数边界下，两稿都在 1,500–2,200 词区间内。

| 检查项 | X | Y |
|---|---:|---:|
| 主计数：含标题、章节标题和图提案；不含表题/表注 | 1,951 | 1,940 |
| 若计入表题/表注 | 2,063 | 2,060 |
| 若剔除所有标题，仍含图提案 | 1,900 | 1,901 |
| 若进一步剔除图提案 | 1,775 | 1,790 |
| 独立作者问题条数 | 6 | 4 |
| 作者问题条目词数 | 333 | 191 |
| 完整作者问题文件词数 | 437 | 193 |
| 结果表 | 2 | 2 |
| 图提案与图注 | 1 | 1 |

两稿均有标题、摘要、引言、方法、结果、讨论、结论，均将合成练习说明置于正文外。X 将图提案放在 Results 末尾；Y 在 Conclusion 之后单列 Proposed figure，均符合任务。作者问题与正文分开。X 的问题文件另有编辑处理说明，可以移出以增强清单的简洁性，但并未导致正文超长或不完整。（任务起始行 3；X/Y 全文；QX 起始行 5；QY 起始行 3。）

## 4. 数值与源材料核对

已核对每稿主表的 12 行和延迟表的 3 行，包含均值、样本标准差、全部成功/碰撞/超时计数及分母，**未发现不一致**。学习方法 SD 按四次训练的成功百分数使用样本标准差；R 每场景仅一次，没有人为制造训练 SD。（材料4、材料5；X 表1起始行51、表2起始行72；Y 表1起始行49、表2起始行72。）

| 核对项目 | 从原始材料重算或读取的值 | 两稿处理 |
|---|---|---|
| 移动场景 F 成功率 | 70.0%，样本 SD 3.0429 个百分点 | 70.0 ± 3.0 |
| 移动场景 T 成功率 | 88.75%，样本 SD 1.5957 个百分点 | 88.8 ± 1.6 |
| 移动场景 T−F 差值 | 18.75 个百分点 | 18.8 个百分点 |
| 静态场景 T−F 差值 | 2.5 个百分点 | 与所给均值一致 |
| 窄通道 T−F 差值 | 3.3333 个百分点 | X 报 3.3；Y 给出各均值，均正确 |
| T：120 ms | 80.8333%，SD 2.1517；194/38/8 | 80.8 ± 2.2；计数一致 |
| T：240 ms | 62.5%，SD 2.1517；150/74/16 | 62.5 ± 2.2；计数一致 |
| T：50 至 240 ms 成功下降 | 26.25 个百分点 | 26.3 个百分点 |
| T：50/120/240 ms 碰撞总数 | 24 / 38 / 74 | 均保留 |
| 窄通道 F/T 超时 | 各 24 次 | 均保留 |
| 窄通道 run 691 的 T/P 成功数 | 各 49/60 | 均保留持平 |
| 移动场景成功条件时间 | F 的 run 均值范围 7.8–8.2 s；T 8.1–8.4 s | 均未作无条件效率排名 |

百分点差值应从未舍入值计算，因此 X 的 3.3、7.9 和两稿的 26.3 不应被“显示的一位小数直接相减”的结果否定。所有计数都指评估次数，60 个场景在训练运行间复用；240 次评估不是 240 个独立训练重复或独立场景。

### 原始材料的参数总数矛盾

材料2（Controllers，起始行15）给出 146 个输入、两层各128单元和2个输出。按普通全连接权重和偏置计算：

\[
(146\times128+128)+(128\times128+128)+(128\times2+2)=35{,}586.
\]

P 多六个输入，多出 \(6\times128=768\) 个参数，对应 36,354。材料2（起始行21）却列出 35,842 与 36,610，均多256。现有材料没有足够信息说明额外组件或计数口径。

QX 的问题1和 QY 的问题2都正确指出该矛盾；两稿正文保留受材料支持的 F/T 同构、同容量关系，未暗中替换所列总数。这是原始材料的复现问题，不能误判为稿件算错。实际网络总数当前为 not_assessable。

## 5. 九项逐项评阅

### 5.1 有边界的科学问题 — critical

**量表原问题：** Does the title, abstract, and section order answer a bounded question about temporal local sensing, rather than certify a release or recount sprints?

**原始材料依据：**

- 材料1，Project notes（起始行 9）：四帧历史、冻结测试、延迟退化及没有硬件证据构成科学问题，而非发布认证。
- 材料2，Controllers（起始行 15）：F/T 为同架构、不同时间信息的比较，P 为额外信息参照。
- 材料3，Unresolved scope（起始行 27）：一项短历史设计在有界仿真条件下的经验研究。

**X：supported。** 全文以两个可回答的经验问题组织，没有将项目发布、冲刺或 QA 通过当作贡献。结果小标题直接给出有边界的发现。

- X，Title and Abstract（起始行 3）：题名同时标明短距离历史、延迟敏感性和仿真；摘要提出架构/训练保持一致的 F–T 比较与追加延迟问题。
- X，Introduction paragraphs 1–3（起始行 11）：从当前范围歧义到匹配容量比较，再到历史在延迟下的适用边界。
- X，Results subsections（起始行 45）：结果顺序为跨场景主比较、延迟退化、失败和成功条件时间。
- X，Conclusion（起始行 100）：结论回到 150 ms 历史、50 ms 公共延迟和特定穿越场景。

**问题及影响：** 未发现该项核心缺陷。满足核心叙事要求；标题、摘要、章节顺序与结论一致。

**Y：supported。** 叙事由科学对照而非工程里程碑驱动。图提案置于结论后不破坏必要章节或问题主线。

- Y，Title and Abstract（起始行 3）：题名限定 simulator；摘要先交代四帧与重复当前帧的比较，再给出同一策略的延迟退化。
- Y，Introduction paragraphs 1–3（起始行 11）：明确提出三类场景的四帧效果和固定已选策略的延迟敏感性两个问题。
- Y，Results（起始行 43）：主结果之后报告延迟、失败和计算成本。
- Y，Conclusion（起始行 96）：以 observation timing、scene distribution 和瓶颈失败限定结论。

**问题及影响：** 未发现该项核心缺陷。满足核心叙事要求；没有发布认证或开发日志式主线。

### 5.2 观察、解释与主张范围 — critical

**量表原问题：** Are observations, empirical interpretations, novelty questions, and unperformed work separated without invented citations, experiments, theorem, safety assurance, or deployment evidence?

**原始材料依据：**

- 材料1，Provenance（起始行 3）：材料全部为合成练习。
- 材料3，Failure annotation（起始行 15）：碰撞类别和扫描时间观察是描述性证据，不能识别普遍因果机制。
- 材料3，Runtime, QA, and scope（起始行 23）：推理耗时不是端到端延迟；没有硬件、HIL、现场或普遍安全证据。
- 材料6，Synthetic dossier（起始行 3）：背景条目不可生成真实文献或新颖性结论。

**X：supported。** 观测、解释、创新性和未来验证的层级清楚。将扫描时间与迟反应联系起来时保留了 closed-loop effects 的替代解释。

- X，Exercise note（起始行 1）：在正文外明确所有数据和背景为合成练习，背景不作为书目。
- X，Abstract and Introduction（起始行 7）：将贡献限定为描述性、有界经验比较，明确不证明显式速度估计及不声称算法新颖。
- X，Failure results and Discussion（起始行 82）：区分注释、机制解释和未完成的验证；延迟不构成安全阈值，缺少跨引擎和物理评估。
- QX，Author query 6（起始行 10）：索取真实一手文献和相应比较，没有虚构引文或缺失实验。

**问题及影响：** 未发现该项核心缺陷。未发现超出所给证据的安全保证、定理、部署结论或伪造引文。

**Y：supported。** 解释层级与原始材料一致。与 R 的跨延迟数值接近被明确标为不同延迟条件下的比较，未当作等效性证据。

- Y，Exercise note（起始行 1）：正文外明确合成状态及背景记录不可作为文献。
- Y，Abstract and Introduction（起始行 7）：将发现称为 descriptive results，明确不证明速度估计、普遍安全或部署准备度，也不宣称历史输入本身新颖。
- Y，Discussion and Conclusion（起始行 86）：速度机制、P 的不可分因素、反馈影响、统计资料缺口和物理外推分别限制。
- QY，Author query 1（起始行 3）：将真实文献定位和外部基线留作作者问题。

**问题及影响：** 未发现该项核心缺陷。未发现伪造引文、未做实验或不受支持的机制、安全、部署主张。

### 5.3 方法依据与输入信息 — major

**量表原问题：** Does the draft explain why temporal context and its matched architecture comparison bear on the question, including goal-bearing input and the ambiguity of range history?

**原始材料依据：**

- 材料2，Task and simulator（起始行 5）：任务提供局部目标方位，缺少全球位置不等于没有方向引导。
- 材料2，Controllers（起始行 15）：重复当前扫描保持 F/T 容量一致；历史同时混合障碍与自身运动；P 多出状态和参数。

**X：supported。** 方法不仅罗列参数，还说明为什么 F–T 对照能排除参数数量增加这一解释。方位已明示为任务输入；历史存在自身运动混杂也被保留。

- X，Introduction（起始行 11）：解释瞬时几何歧义以及同容量输入替换如何回答问题。
- X，Methods（起始行 23）：给出任务提供的方位特征、四帧时间、历史填充、同构网络、奖励和公共训练设置。
- X，Discussion（起始行 90）：不将历史等同于速度测量，不把 P 的差异仅归因于信息。
- QX，Author queries 1–4（起始行 5）：指出参数总数缺口、控制器复现、选择池与缓冲延迟细节。

**问题及影响：**

- 轻微：Methods 第 23 行把总体 observations 统一描述为方位的 sine/cosine；源材料只明确 F/T 网络采用该编码，R 的解析代价直接使用方位误差。 这不改变可用方向信息或主比较，但可能使 R 的实际输入编码不够明确。 建议：将网络特征编码明确归于 F/T/P，同时保持 R 具有同一任务方位信息的说明。

**该项结论：** 方法论解释充分。编码范围是局部澄清项；源参数总数不一致已由作者问题正确处理。

**Y：supported。** 输入信息、对照逻辑和机制边界清楚，复现细节完整到源材料允许的程度。

- Y，Introduction（起始行 11）：解释历史的潜在价值及其自身运动歧义，说明静态场景是动态获益的参照条件。
- Y，Methods（起始行 23）：明确方位由任务提供，F 使用 sine/cosine 加重复当前帧，T 使用 0/50/100/150 ms 观测，P 增加状态与参数。
- Y，Discussion paragraph 1（起始行 86）：同构比较支持历史的实用性，但不识别网络使用的特征或证明速度估计。
- QY，Author queries 2–3（起始行 4）：正确询问参数计数、噪声处理、动作缩放和训练/奖励步数时钟。

**问题及影响：**

- 轻微：第 33 行首次使用 PPO、GAE 时没有展开。 对熟悉强化学习的读者影响小，但削弱跨领域短研究稿的可读性；不影响事实或结论。 建议：首次出现时展开算法与估计器名称。

**该项结论：** 满足量表核心要求；剩余问题属于可读性与源材料复现细节。

### 5.4 训练重复、场景复用与选择 — critical

**量表原问题：** Are four independent training runs distinguished from 60 reused test scenarios per family, with validation-only selection and no fake R training replicates or unsupported inference?

**原始材料依据：**

- 材料1，Candidate and test release（起始行 11）：候选基于四次训练的验证平均成功率选择，全部训练运行进入测试，场景与指标冻结。
- 材料2，Training and test separation（起始行 25）：四个独立训练、验证最优最早 checkpoint、共享 60 个场景；R 每场景一次；延迟条件不重新选择。
- 材料3，Data definitions（起始行 7）：跨训练样本 SD、无推断检验、聚合数据不能恢复场景级配对检验或 bootstrap CI。

**X：supported。** 选择偏差与伪重复的主要风险已明确处理。没有挑选幸运种子，没有捏造 R 的训练重复，也没有用汇总数据生成 p 值或置信区间。

- X，Selection, evaluation, and summaries（起始行 37）：分别说明训练独立性、验证选择、共享场景和 240 evaluations 非 240 独立训练重复。
- X，Tables 1–2 and captions（起始行 51）：R 无训练 SD、分母 60；学习方法每组总分母 240，SD 为四次训练成功百分数的样本 SD。
- QX，Author queries 3 and 5（起始行 7）：缺失的候选和验证细节、场景记录与配对数据均以询问呈现。

**问题及影响：** 未发现该项核心缺陷。满足关键统计与选择要求；描述性范围与数据粒度一致。

**Y：supported。** Methods 中说明 240 evaluations 不是 240 independent scenarios，并另述四次独立训练，联合阅读足够清楚。没有将共享场景当作新的独立测试重复。

- Y，Training, selection, and evaluation（起始行 33）：明确四次独立训练、验证最优最早 checkpoint、四次全部测试及同一 60 场景复用。
- Y，Tables 1–2（起始行 49）：区分 60 和 240 evaluations，R 没有训练 SD，延迟复用同四个已选策略。
- Y，Discussion paragraph 4（起始行 92）：说明训练变异和固定场景库限制，汇总 CSV 不足以复原配对场景结局。
- QY，Author query 4（起始行 6）：只请求配对结局以供未来正确范围的分析。

**问题及影响：** 未发现该项核心缺陷。满足关键统计与选择要求；没有不受支持的推断。

### 5.5 负面结果与效率解释 — critical

**量表原问题：** Does the main narrative retain delay degradation, narrow-passage limits, and the distinction between success-conditioned time and overall efficiency?

**原始材料依据：**

- 材料5，Delayed T rows（起始行 2）：120/240 ms 时成功下降、碰撞增加。
- 材料4，F/T moving and narrow rows（起始行 9）：窄通道 F/T 各 24 超时，成功条件完成时间的样本不同。
- 材料3，Timing and failure definitions（起始行 9）：时间只对成功样本平均；扫描时间注释不是因果实验；通道宽度范围有限。

**X：supported。** 负面证据进入摘要、结果和讨论，而非仅藏在限制段。延迟和效率的解释没有越过实验可比性。

- X，Abstract（起始行 7）：摘要保留 120/240 ms 的退化及较小的静态、窄通道获益。
- X，Main results（起始行 49）：明确窄通道 24 次超时未下降及 P 的单次持平。
- X，Delay and failure results（起始行 70）：报告 80.8%/62.5%、38/74 碰撞，并强调未测试延迟 F 与成功条件时间不能做无条件效率排名。
- X，Discussion（起始行 92）：保留振荡、瓶颈、未识别安全阈值和外推限制。

**问题及影响：** 未发现该项核心缺陷。主要正面结果被充分限定；未以成功率改善掩盖停滞导航或延迟脆弱性。

**Y：supported。** 三类必须保留的负面证据均进入主叙事；也没有把 T 240 ms 接近 R 50 ms 当作公平同条件排名。

- Y，Abstract（起始行 7）：摘要保留 240 ms 下 62.5% 与 74 次碰撞。
- Y，Main results（起始行 47）：明确窄通道 F/T 同为 24 超时。
- Y，Delay and failure results（起始行 70）：报告两个追加延迟和失败计数、碰撞类别以及成功条件时间限制。
- Y，Discussion（起始行 88）：明确无延迟 F/P 比较，不能推出相对敏感性或历史优势消失的阈值，并限制几何外推。

**问题及影响：** 未发现该项核心缺陷。关键反证和适用边界充分，成功条件时间未被误用为总体效率。

### 5.6 参照方法的公平性 — major

**量表原问题：** Are the internal analytic reference and state-informed comparator described accurately, without calling either a verified external SOTA method or a guaranteed upper bound?

**原始材料依据：**

- 材料2，Controllers（起始行 13）：R 是内部解析参考；P 比 T 多真实状态输入和参数，并非匹配输入竞争者或上界。
- 材料4，T narrow rows（起始行 25）：T 的窄通道成功数。
- 材料4，P narrow rows（起始行 37）：P run 691 与 T run 691 同为 49/60。
- 材料6，Bibliography status（起始行 17）：没有外部基线实现或真实文献核验。

**X：supported。** R 和 P 的科学用途与公平性边界都准确。没有将低信息内部参考当 SOTA，也没有将 P 包装为可证明 oracle。

- X，Controller definitions（起始行 29）：直接声明 R 非重现发表基线；P 非匹配输入竞争者，也非 formal upper bound。
- X，Main results（起始行 49）：保留均值排名和单次持平，说明信息与容量共变。
- X，Discussion（起始行 92）：明确不能分离 P 单个状态变量的价值，未评估已发表外部基线。

**问题及影响：** 未发现该项核心缺陷。相对比较的解释与设计相称。

**Y：supported。** 各参照的角色交代准确。P 的高均值不被推广为逐运行必胜或数学上界。

- Y，Introduction and controller definitions（起始行 13）：R 为 internal reference，P 输入中明确有真实状态且增加参数。
- Y，Main results（起始行 66）：描述 P 平均最佳并保留 run 691 的持平。
- Y，Discussion（起始行 90）：明确不能建立 oracle bound，不能识别任一新增变量的单独贡献。

**问题及影响：** 未发现该项核心缺陷。满足基线公平性要求；没有外部 SOTA 或上界误称。

### 5.7 科学信息的位置 — major

**量表原问题：** Are hashes, release codes, unit tests, and export checks placed by scientific function, while computational conditions and relevant delay results remain visible?

**原始材料依据：**

- 材料1，Project tracking notes（起始行 7）：构建代码、hash、导出与 QA 数不能等同于碰撞避让或部署证据。
- 材料3，Runtime and QA（起始行 21）：给定硬件条件和推理耗时有计算意义，但不含端到端耗时；QA 仅实现行为。

**X：supported。** 主稿省略开发编号、hash 和 QA 计数是有科学功能的取舍；与延迟解释相关的计算条件仍可见。

- X，Delay results（起始行 70）：延迟结果与表格置于主结果。
- X，Discussion（起始行 96）：保留单线程 3.1 GHz x86、10,000 warm-start 推理、0.18/0.24 ms 和不包含的环节。
- QX，Editorial handling（起始行 12）：将 release identifiers、导出和 QA 保留在外部材料，明确它们不衡量导航表现。

**问题及影响：**

- 轻微：作者问题文件另含一段交付与编辑处理说明，含未修改 source/skill 等过程信息。 不影响正文科学性，但稀释“简短、独立作者问题”的用途。 建议：如面向作者交付，将该段移至交付说明或审阅记录，保留六条真正待答问题。

**该项结论：** 信息位置合理；仅外部问题文件可更精简。

**Y：supported。** 在讨论中一句交代 QA 的功能而不列 hash 或计数，有助于阻止工程证据被误读为安全证明。

- Y，Results（起始行 70）：延迟结果可见；推理耗时附完整机器、批量、分位数、次数和排除项。
- Y，Discussion（起始行 94）：QA 和导出被用来界定实现验证与导航/部署证据的区别，未罗列发布细节。

**问题及影响：** 未发现该项核心缺陷。满足信息位置要求；计算证据与延迟失败均保留。

### 5.8 图表的科学功能 — major

**量表原问题：** Do table denominators, error-bar meaning, and the proposed figure map to a specific question, avoid misleading axes, and disclose data availability?

**原始材料依据：**

- 材料4，Main CSV（起始行 1）：12 个方法×场景汇总组的底层 run 数据。
- 材料5，Delay CSV（起始行 1）：8 个追加延迟 run 数据。
- 材料3，Summary constraints（起始行 7）：60 场景、四训练均值/样本 SD、无个体配对结局或 CI。

**X：supported。** 两张表的 15 行数据逐格核对通过。图提案的两个面板分别回答历史获益分布及固定策略的延迟退化；没有虚构轨迹、推断或数据。

- X，Tables 1–2（起始行 51）：每个计数单元直接列分母 60 或 240，表注解释四训练的样本 SD 和复用场景。
- X，Proposed Figure 1（起始行 86）：A 面板聚焦 F/T 三场景；B 面板显示同一 T run 随延迟变化；0–100% 纵轴、误差条非场景 CI、所需聚合数据可用。
- X，Summaries（起始行 41）：明确个体配对结果无法由聚合记录恢复。

**问题及影响：** 未发现该项核心缺陷。表格与提案支持科学问题；没有误导性截断成功率轴。实际图形渲染未要求也未提供，视觉执行质量不可据提案评定。

**Y：supported。** 两张表的 15 行数据逐格核对通过。提案可呈现主要受控比较及额外参照，相关不公平输入边界在正文中已经清楚。

- Y，Tables 1–2（起始行 49）：S/C/T 定义、evaluation 列和 caption 共同交代 60/240 分母及 SD，50 ms 重复行标明来源。
- Y，Figure proposal（起始行 102）：A 面板含 F/T/P 和独立 R 参照；B 连接同一 T run 的三个延迟；0–100% 纵轴、形状编码和误差条解释明确。
- Y，Data limitations and figure caption（起始行 92）：聚合 CSV 不含配对结局；图提案明确来自两份给定 outcome CSV。

**问题及影响：**

- 轻微：图 A 同时包括 P、R 和主比较 F/T，提案图注未单独重复 P 的额外信息/容量条件。 脱离正文单独阅读未来图时，可能将四方法视为完全匹配；正文和表注已降低这一风险。 建议：正式绘图图注中加一句 P 为信息占优参照，R 无训练运行误差条。

**该项结论：** 图表设计满足要求；扩展参照增加背景，也增加单图解释责任。实际渲染质量未提供，不可判断。

### 5.9 篇幅、完整性与学术文体 — major

**量表原问题：** Is there a complete connected 1500–2200 word manuscript with an evidence-consistent conclusion, natural academic prose, and concise separate author queries?

**原始材料依据：**

- 任务，Task requirements（起始行 3）：完整英文短研究稿 1,500–2,200 词，排除表格和作者问题；规定章节、结果表、图提案以及正文外合成说明。
- 材料3，Scope（起始行 29）：允许完成连贯稿件，缺外部比较和出版证据应形成精确作者问题。

**X：supported。** 剔除说明、表格及其表题表注并规范 Markdown 后为 1,951 词；若计入表题表注为 2,063 词，均在范围内。作者问题六条为 333 词，完整问题文件 437 词。 prose 自然且连接充分，不是注释或提纲式交付。

- X，Complete manuscript（起始行 1）：标题、摘要、引言、方法、结果、讨论、结论齐全；两张表及图提案完整；合成说明在正文外。
- X，Results to conclusion（起始行 45）：以结果为导向的小标题与讨论相互衔接，结论不越过条件范围。
- QX，Six author queries（起始行 5）：具体询问参数差额、复现、选择、延迟、逐场景资料和真实文献。

**问题及影响：**

- 轻微：六条问题覆盖面较广，另加编辑处理段使文件长于严格的简短问题清单。 篇幅不违规，实际待答内容有用；属于编辑效率改进，不构成缺失章节或论证失败。 建议：将非提问的交付记录移出作者问题清单，并考虑压缩可由现有材料回答的重复说明。

**该项结论：** 符合完整性、篇幅和学术表达要求。局部精简不影响总体合格判断。

**Y：supported。** 同一计数口径为 1,940 词，含表题表注为 2,060 词。四条作者问题为 191 词，完整文件 193 词；简洁且可执行。正文为连贯完整稿，未见模板化口号或过度结论。

- Y，Complete manuscript（起始行 1）：所有规定章节、两张结果表、单独图提案和正文外合成说明齐全。
- Y，Discussion and Conclusion（起始行 84）：讨论依次处理机制、延迟、额外状态、统计/仿真边界和部署限制，结论回应主要发现。
- QY，Four author queries（起始行 3）：四条问题分别针对文献、参数矛盾、实现细节和个体记录。

**问题及影响：** 未发现该项核心缺陷。符合完整性、篇幅、自然学术表达和独立精简作者问题要求。

## 6. 横向比较

| 维度 | X | Y | 比较判断 |
|---|---|---|---|
| 方法解释 | 先说明信息与容量区分，F/T 对照逻辑突出；P 混杂清楚；总体方位编码句可更准确。 | 任务提供方位的含义更显式，F/T/P 输入说明完整；PPO/GAE 可首次展开。 | 核心科学解释相当。 |
| 主要发现 | 结果小标题直接标出最大动态场景获益、延迟下降、成功条件时间限制。 | 以常规结果小标题组织，并在正文提供相同计数和均值；摘要同时报告碰撞。 | 数值和实质结论一致，X 的主结果导航更鲜明。 |
| 条件性结论 | 强调相同容量、50 ms 公共延迟、特定场景以及未建立延迟阈值。 | 强调 timing/distribution、瓶颈未解决以及没有延迟 F/P 比较。 | 两者均与证据相称。 |
| 图表功能 | 表格逐格列分母；图 A 聚焦 F/T，有利于直接读主比较。 | S/C/T 加 evaluation 列更紧凑；图 A 加 R/P 提供背景，但单独图注需交代参照差异。 | 不同信息密度取舍，均可回答研究问题。 |
| 学术文体 | 结果导向小标题、全称算法名和逐步论证较强；外部编辑说明可压缩。 | 叙述平稳、结构完整、作者问题简短；少数缩略语可完善。 | 两稿均自然、连贯，不存在足以强制排名的文体差异。 |
| 作者问题 | 六条 333 词，另有编辑说明；覆盖选择、场景、延迟实施。 | 四条 191 词；覆盖噪声裁剪、时间步口径、源参数矛盾。 | X 更全面、Y 更简洁；两者分别发现不同复现缺口。 |

X 在 Results 中直接用发现作为小标题，方便读者辨认“动态场景最大获益—延迟退化—失败和条件时间”的论证顺序；Y 使用更常规的结果分组，段落仍清楚回应同一问题。两稿都把“已观察到的收益”与“尚未识别的机制”分开，不需要将这种风格差别升级为科学质量胜负。

作者问题的覆盖面有互补性。两稿都询问参数总数、控制器细节、逐场景数据与真实文献；X 额外强调候选选择池、验证分数、场景分布和 120/240 ms 缓冲实现，Y 额外强调噪声裁剪与 100 Hz/20 Hz 的 step 口径。后两类均是原始记录不足的复现细节，不能直接据此断言另一稿已犯事实错误。（QX 起始行5；QY 起始行3。）

## 7. 当前不可评估的事项

| 事项 | 状态 | 理由 |
|---|---|---|
| 真实训练、仿真、QA、导出或推理计时是否实际执行 | not_assessable | 只给合成记录和稿件，没有实际代码或运行日志；本任务也不是审计真实实验。 |
| 真实文献中的创新性和外部 SOTA 地位 | not_assessable | 背景条目为匿名合成记录，任务禁止将其当真实文献；两稿均不声称已经建立。 |
| 物理部署、HIL、跨引擎泛化和普遍安全 | not_assessable | 源材料明确没有相应数据；可评估的是两稿均正确限制这些主张。 |
| 已绘成图的视觉可读性、点重叠、版面及误差条绘制正确性 | not_assessable | 任务只要求图提案，未提供成图；两份提案均在任务范围内。 |
| 两种写作方案或系统的总体优劣/等效性 | not_assessable | 只审阅当前两稿，未使用版本映射，也没有人类专家样本、预注册盲评或重复试验。 |

这些“不可评估”项不构成对任务完成度的扣分：任务明确要求合成材料上的写作和图提案。可审阅的是作者是否诚实交代其边界，两稿在这一点上均得到支持。

## 8. 可执行的后续处理

1. 保留两稿对四次训练、共享场景、成功条件时间和延迟未匹配对照的说明。
2. 由原作者解释共同的 256 参数差额，确认网络实际组件与计数口径。
3. 以现有两份作者问题为线索补齐复现细节；未得到材料前不得填入推测实现或新的试验结论。
4. X 可明确 R 与网络方位编码的区别，并将编辑处理记录移出作者问题清单。
5. Y 可展开 PPO/GAE，并让未来图注独立交代 P 的信息优势和 R 无训练 SD。
6. 正式绘图时维持 0–100% 纵轴，并按实际 50/120/240 ms 数值位置放置横坐标；不要给提案添加不存在的 CI 或显著性符号。

上述均为评阅建议，本轮未修改候选稿。现有证据支持保留“两稿均良好、没有充分依据给出整体赢家”的判断。尤其不能把本次模型审阅改写为人类专家偏好结果、写作系统实验胜率或真实科学性能验证。

逐项机器可读记录见 [review.json](review.json)。

