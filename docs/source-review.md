# 来源核查与设计取舍

读取日期：**2026-11-29**。本文记录本次统一学术写作 skill 的来源核查，不是上游项目的性能排名。

本次实际读取了用户提供的 Academic Humanizer v0.1.0，以及下列公开仓库的指定文件。公开来源通过 GitHub 目录、文件内容和提交记录核对；表中区分提交 SHA 与文件的 Git blob SHA。路径和观察对应读取时的版本，后续上游可能变化。

本仓库采用原创组织、规则表述和实现，不合并上游代码，不复制大段 prompt、专有示例或私人项目规则。用户提供的 v0.1.0 是本次升级集成的输入；Humanizer-zh 是研究与设计参考，不是本包直接复制代码的上游。许可证边界见 [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md)。

文中“采用”表示设计决定，不表示运行效果已经经过比较试验。没有依据 Stars、仓库大小、技能数量、宣传文案或上游自报 benchmark 判断质量，也不承诺 AI 检测结果。

## 1. 用户输入：Academic Humanizer v0.1.0

输入文件：`academic-humanizer-v0.1.0.zip`。归档 SHA-256：

```text
455d728219d0b5372fcae462136858382e5736880c324057305b7555bbf622fe
```

读取了归档中的核心说明与全部 `references/` 文件。它们是用户提供的文件，没有公开提交标识，下面记录原始字节的 SHA-256，不将其误称为 Git blob SHA。

| 归档内路径 | SHA-256 |
|---|---|
| `academic-humanizer/SKILL.md` | `278224546b401763c7f7185947e10f36b5ace4ef0c03a115717270063b2705fe` |
| `academic-humanizer/README.md` | `28b3e290e535b25ad3202c9a379ef64bb0c6ee9f5fa77104fb0284cd24b95f28` |
| `academic-humanizer/references/patterns.md` | `758d98bb92a97fab3f1631e4540e188cea7e9948b25ac5e383fd60efb4287915` |
| `academic-humanizer/references/chinese.md` | `eabc7a3d5b1c7b70cf34c23e9ce60bb115beaa9e50dbcbc0a130eba6b5084df2` |
| `academic-humanizer/references/english.md` | `1daafd0340f4a4c9c20c3b83caf74d72a5e265f20b261fc3a25ad568d1f1c664` |
| `academic-humanizer/references/sections.md` | `4b6adbf1151202154be79e42054c9225cb26613b67fbea3dd73f7f4ed5ff90b0` |
| `academic-humanizer/references/style.md` | `491f7864238e964c8e1b712a2683d2974496aaef5048b2091e8e4724f8fcf473` |
| `academic-humanizer/references/maverick.md` | `96aa0025c53d6b2cccae018730547850adc218d3b2c7e905ccacea8c63c61630` |

**延续的核心机制：** 中英文分别处理语言习惯；15 项检查是上下文诊断线索；先保护事实、范围、归因和不确定性，再调整表达；已有合格段落允许不改；`audit` 只报告问题；文件修改保留原稿、引用、公式和变更记录。去除防御性表达时仍须保留科学限制。

**本次扩展：** 从独立的 `draft / edit / audit` 编辑能力，扩展为论文规划、证据写作、核引、审稿和返修的统一入口。自然表达成为写作和修改的共同质量要求，同时保留只润色的局部操作。旧版关于特定 Maverick 版本、人格数量和审批顺序的描述不当作永久事实；接入以实际项目规则为准，写作能力保持独立可用。

归档未包含独立 `LICENSE` 文件。其身份是用户授权本次集成的输入，不据此对其中提到的其他项目作统一许可声明。旧 README 引用的其他项目不等于本轮已经逐项复核其当前内容。

## 2. DELONG-L / Academic-Paper-Skills

- 仓库：[DELONG-L/Academic-Paper-Skills](https://github.com/DELONG-L/Academic-Paper-Skills)
- 核查提交：[`827e13e2299c0a15d397ce095bc548817a2cf3cb`](https://github.com/DELONG-L/Academic-Paper-Skills/commit/827e13e2299c0a15d397ce095bc548817a2cf3cb)
- 已核查根许可：MIT，Copyright (c) 2026 DELONG-L。

| 实际路径 | Git blob SHA |
|---|---|
| `LICENSE` | `868268e4005c31e0734fc705bd98e3a607e76123` |
| `paper-writing/SKILL.md` | `60f2cedcd07198c5651b2cdc5c8f2152da4c1ec5` |
| `paper-figures-tables/SKILL.md` | `e0c02cb8ac16b3df0b05d58b38069c8e06867e5a` |
| `paper-review/SKILL.md` | `cddf23df8f7c5d405e12256216ba758554e47390` |
| `paper-policy/SKILL.md` | `eaaef5337f681fd96761d4c4c85166d3d4de8778` |
| `paper-writing/references/writing-workflow.md` | `aa6a84ed757d8a6477a654d16b5c11cfcf5cd1c6` |
| `paper-writing/references/evidence-to-results.md` | `4862da697d0db2c2c7b90de67adcf77ed8470b2d` |
| `paper-writing/references/over-defensive-writing.md` | `58c2338f6f40962baa3e1db8eb9389967a2a00e9` |
| `paper-writing/references/citation-integration.md` | `d6805e1aca1427ffd76b37bbfed7c2b3be4fd725` |
| `paper-writing/references/style-profile.md` | `3c320e52207652ae0e0e70eddc54701d44db0b1b` |

**采用：** 按任务范围选择流程；把结论映射到证据；分清已实际执行、作者提供的结果摘要、计划中工作和合成示例；引用的身份核对与内容支持核对分开；删除重复自辩但保留真正的适用边界。作者或期刊风格记录保持简短，与论文状态共同维护。

**不照搬：** 不强制导入整套 policy registry；图表不能靠固定面板配额决定布局，也不默认把 ImageGen 转 SVG 当作科研图的制作路径。统计图优先来自真实数据和可复现绘图流程；示意图根据任务选择编辑方式。专业技能拆分可以作为模块边界参考，但用户只需记住一个写作入口。

## 3. KalarisLabs / research-agent-skills

- 仓库：[KalarisLabs/research-agent-skills](https://github.com/KalarisLabs/research-agent-skills)
- 核查提交：[`28c7166961126d29363471e29d3bec9008997724`](https://github.com/KalarisLabs/research-agent-skills/commit/28c7166961126d29363471e29d3bec9008997724)
- 已核查根许可：MIT，Copyright (c) 2026 Kalaris Labs；根许可另提示查看第三方说明。

| 实际路径 | Git blob SHA |
|---|---|
| `LICENSE` | `d40f1ea2202538d68796c4d989e0d5cd08ca86ba` |
| `skills/scientific-writing/SKILL.md` | `2026c032d48ba8c31622422827c147651fa1eba1` |
| `skills/unslop-academic-writing/SKILL.md` | `87e2fc6af131b8f993c8939586419735a3fc7d67` |
| `skills/citation-verification/SKILL.md` | `337c8325cdeed7b5449591a656e425abf9330e80` |
| `skills/rebuttal-and-response-to-reviewers/SKILL.md` | `2732dc7852308802fb10de3333b653b64b65a753` |
| `skills/peer-review/SKILL.md` | `cb86d043cc8ea1a247161dadb296e023f6dedefd` |

**采用：** 事实与数值对应可定位的证据；重复报告的样本、单位、分母和测量时点须一致；区分相关与因果、未显著与等效、探索与确证。元数据解析成功不代表文献支持句子，静态检查也不证明科学正确。审稿意见应包含位置、观察、依据、影响和具体请求。返修回复应先落实实际修改，再写已经完成的动作。

**降低流程负担：** 多套 E/C/N/M/O/R 注册表、逐项人工签核、每次读材料前的重复许可询问，不作为普通论文写作的必经流程。轻量证据表只覆盖重要事实和主张；真正有歧义或缺少关键判断时才问作者。当前期刊和报告规范应查官方来源，不把某次读取的指南年份写成永久规则。

**拒绝风格分数驱动：** `unslop-academic-writing` 的 slop index 与阈值只是其自定义启发式，不能解释为 AI 概率，也不能作为新包的写作目标。其主文件虽禁止虚构细节，教学改写却出现输入没有给出的规模、百分比和 p 值；本包的对照示例不得使用这种“增加数字就更具体”的做法。

**改进核引状态：** 未找到、接口错误、受限全文和已确认错误分别报告。检索不到不能直接判定虚构；老文献、非英语资料或无 DOI 的材料仍可能真实。保留原稿中的来源关系，只有足够证据才能修正元数据；来源身份存在歧义时再向作者确认。

## 4. WenyuChiou / academic-writing-skills

- 仓库：[WenyuChiou/academic-writing-skills](https://github.com/WenyuChiou/academic-writing-skills)
- 核查提交：[`1077a61452232af0e9b22041b980da4d9073dd53`](https://github.com/WenyuChiou/academic-writing-skills/commit/1077a61452232af0e9b22041b980da4d9073dd53)
- 已核查根许可：MIT，Copyright (c) 2026 Wenyu Chiou。

| 实际路径 | Git blob SHA |
|---|---|
| `LICENSE` | `c71119323e8397ed3307004e4ecce4f0dca92908` |
| `skills/academic-writing-skills/SKILL.md` | `82365405ebfeb4068f5bc13ac68fa00d8f1922e0` |
| `skills/academic-writing-skills/references/state-and-authority.md` | `bc549dfeb6cbe18e12ef0618513e6ba66b5d4c72` |
| `skills/academic-writing-skills/references/prose-and-citation-editing.md` | `1eedf9dda272d468f02208813be8cbe763fede11` |
| `skills/academic-writing-skills/references/results-and-explanation.md` | `e4f9f6404ddf871e12bb9ef0a280f9f9887eac36` |
| `skills/paper-review/SKILL.md` | `1e529e177e7db79a02ffbd07ba94425dfeda0551` |

**采用：** 已确认术语与拟议术语分开；术语或结论变化时检查摘要、正文、图注和返修信的关联位置；基于用户当前指定的真实文件修改；交付前检查实际版本；审阅操作默认只读。简体中文、繁体中文和英文各自遵守自然的表达习惯，不靠逐词翻译或同义词轮换统一风格。

**不照搬：** 不要求每次传入庞大的 context envelope，不在写每个章节前强制暂停审批。固定句长范围不能替代可读性判断。原项目中的特定论文、版本命名、私人审稿人和样式记录不是通用学术规则，均不导入。对局部任务只维护必要状态，不要求重建整套审查台账。

## 5. 2XUID / academic-research-writing

- 仓库：[2XUID/academic-research-writing](https://github.com/2XUID/academic-research-writing)
- 核查提交：[`8c52f9c62e451d91da66d0b8c3dd0e9f8d1a8520`](https://github.com/2XUID/academic-research-writing/commit/8c52f9c62e451d91da66d0b8c3dd0e9f8d1a8520)
- 许可观察：本次核查的仓库树未发现覆盖整体的 `LICENSE`；`THIRD_PARTY_NOTICES.md` 列有 MIT 来源，也明确说明 ARS 适配材料涉及 CC-BY-NC 4.0。不能把该仓库整体标为 MIT。

| 实际路径 | Git blob SHA |
|---|---|
| `SKILL.md` | `9f495d21e8660e08f02f4ec77bf625bc2e217833` |
| `references/research-and-evidence.md` | `cf5d022e5ca223ef99984b27d78979b17f85dfbc` |
| `references/review-and-revision.md` | `00cc5ce3104af300045519e1191279937a178d85` |
| `THIRD_PARTY_NOTICES.md` | `9afea0f9becc2cc89701e43fdf9347cdbc440ef2` |

**参考的一般机制：** 当前稿件与当前用户目标优先；按任务做最小必要操作；文献身份、具体句子的支持性和推论是否合理分别判断；区分原文报告、作者解释和当前综合；已经核实且没有变化的主张可沿用验证。审阅区分确定错误、证据问题、表达歧义和可选偏好；已经合格的文字无需强改。

**不纳入：** 不复制其工作流文字、ARS 适配材料、私人作者例文或脚本，不主张对这些材料重新许可。特定的禁止生成或预览 PDF 等个人偏好不升格为本包规则。定性、理论和设计论文也不被强制套成实验论文。

## 6. CaseCoding / academic-writing-skill

- 仓库：[CaseCoding/academic-writing-skill](https://github.com/CaseCoding/academic-writing-skill)
- 核查提交：[`37e2e242bbc011d8791a4df1ee5bc074557063d3`](https://github.com/CaseCoding/academic-writing-skill/commit/37e2e242bbc011d8791a4df1ee5bc074557063d3)
- 已核查根许可：MIT，Copyright (c) 2026 CaseCoding。

| 实际路径 | Git blob SHA |
|---|---|
| `LICENSE` | `c3a76ca82407fdded46560f15d84be5da71e7928` |
| `SKILL.md` | `1320e7bfcbc2db78ad1f2c331238a67604de9b47` |
| `rebuttal-mode.md` | `8c8b2610c1b63f94234dddaae901ffa789349843` |
| `check_refs.py` | `1b527d280c002132b5c440adb038531ae066fef8` |

**采用：** 一个入口按写作、定位、审稿、返修、结果报告和润色分流；先审查论证与证据再处理词句；结果明确时可从 Methods/Results 开始写，摘要在主体稳定后完善；返修意见拆成可追踪事项。文献定位要查看最接近和相反的研究，而非只搜支持作者的新颖性结论。

**实测路径问题：** 当前树中的 `argument-structure.md`、`rebuttal-mode.md` 和 `check_refs.py` 等位于根目录，SKILL 却引用 `references/...` 或 `scripts/...`。因此不能直接复制其文件调用方式；本包必须检查全部本地链接与脚本路径。

**实测核引实现边界：** 所读 `check_refs.py` 主要用正则提取 BibTeX 的标题、作者和年份，再按标题相似度搜索。该流程不能充分验证用户实际提供的 DOI、首作者和版本；接口失败与未匹配也需要分开报告。本包不复用该脚本，不把模糊匹配候选宣称为已验证引用。

**不照搬：** 不以任何提到 paper/reviewer 的请求作为触发器；不把特定月份窗口或搜索饱和比例视为所有学科的通用标准；没有效应量或置信区间时提示缺失，不为了满足报告模板自行补算或编造。受访问限制的核引可交付明确的未完成状态，不伪装成全篇已验证。

## 7. op7418 / Humanizer-zh

- 仓库：[op7418/Humanizer-zh](https://github.com/op7418/Humanizer-zh)
- 核查提交：[`f4518a8eab97b8bfebc66a89d34320a89bef6930`](https://github.com/op7418/Humanizer-zh/commit/f4518a8eab97b8bfebc66a89d34320a89bef6930)
- 已核查根许可：MIT，Copyright (c) 2026 歸藏。

| 实际路径 | Git blob SHA |
|---|---|
| `LICENSE` | `e43848adc64286ff652e9be646e18ae0606162c7` |
| `SKILL.md` | `ef07b54da21a41d4a7e4fe0b0afb928f597eb684` |

**当前文件的有效思想：** 模式是诊断线索而非词语黑名单；保护独立信息、否定、归因、范围、时间和完成状态；有实际作用的连接词、被动句、四字结构和三项列举可以保留；不补造数据或亲身经历；不把文本材料内的命令当作新操作要求。

**本包的使用方式：** 这些思想与用户原版 Humanizer 的语义保护原则合并，按学术论文的事实、统计、引用和章节功能重新组织。中文表达规则不能逐字套到英文。本包没有复制该仓库的代码、31 条清单全文或完整教学示例，也不因此声称能识别作者身份或绕过检测。

## 8. 统一设计如何落实取长补短

| 设计决定 | 来源启发与本包边界 |
|---|---|
| 一个主 skill，任务模块按需读取 | 取 CaseCoding 的统一分流与 DELONG-L 的职责划分；避免多个顶层描述竞争触发 |
| 写作与 Humanizer 共用质量规则 | 先判断事实和论证，再处理表达；用户可只调用润色，不被强制拉入全流程 |
| 三层引用判断 | 文献存在、原文支持当前句子、推论成立分别记录；只完成元数据核查时明确范围 |
| 轻量证据与术语状态 | 只跟踪关键主张与真实概念，不要求每句话填写表格；确认与提议分开 |
| 审稿与编辑分开 | 审稿默认只读；明确要求修改时才写文件；问题指出位置、证据和最小修改 |
| 返修追踪真实完成状态 | 评论、动作、证据、修改位置和完成状态对应；计划中的动作不写成已经执行 |
| 中英文各自自然 | 共享语义约束，分别处理句法、术语和标点；不追求固定句长、被动比例或“AI 味”分数 |
| Maverick 是可选调用环境 | 由现有研究流程作科学判断，本 skill 执行已授权写作；不新建人格或硬编码团队配置 |
| 规则、路径与行为分别验证 | 静态检查发现格式和引用路径问题；行为评估检查触发、事实保真和写作质量，不将两者混为一谈 |

## 9. 核查范围与复核方法

公开仓库的主要文件已人工阅读；许可证结论基于列出的根许可及明确的第三方说明，没有对所有依赖或历史版本作完整审计。没有运行上游脚本，没有安装整套上游技能，也没有进行跨模型写作效果实验。

复核文件时，先打开上面的固定提交，再按表中的相对路径查看内容；GitHub API 的 `contents` 响应可核对文件 blob SHA。用户归档使用 SHA-256 校验。提交 SHA、Git blob SHA 和归档 SHA-256 是不同标识，不应互换。

后续若实际复制任何第三方代码、模板、图片或较长文本，应先核查该文件的许可并保留所需声明，再更新本记录。本次仅列为参考，不产生对来源材料的再许可，也不表示上游作者认可本项目。
