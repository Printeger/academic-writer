# Academic Writer

**v0.8.0 · Scientific Editorial Studio**

[合作者审阅](skills/academic-writer/references/coauthor-review.md) · [GLIO3 验收设计](docs/v0.8.0-trial.md) · [GLIO3 实测](docs/glio3-v0.8.0-result.md)

先完成一份可通读的初稿，已有论文直接从指定版本开始。初读、架构、文笔、逻辑、结果、图表和来源七个视角独立审阅，通讯作者随后归纳分歧和修改顺序。彩色批注保留在原稿副本上，离线网页支持按角色筛选。明确只审阅时不修改正文。接受的意见按编号连接到实际改稿和复查。只改一句仍可直接处理。

完整 PDF 交付使用 PyMuPDF，独立会话使用获授权的 AGY CLI。支持离线导入本地意见和回放。原研究数据和稿件不进入安装包。

## v0.7.4 · 修改标记

修改已有论文时，默认同时交付干净版和逐词标蓝版。可信 LaTeX 稿件会生成两份 PDF。打开审阅版的批注面板，即可看到每处改动的具体理由。保留的文字仍为黑色。

[已有论文改稿](skills/academic-writer/references/manuscript-revision.md) · [GLIO3 验收设计](docs/v0.7.4-trial.md) · [实测结果](docs/glio3-v0.7.4-result.md)

可以直接说“用原稿重写引言和方法开头，把图 1 的信息流讲清楚。保留公式和实验表，交付新稿与逐段对照”。只改一句时直接编辑。深度改稿由原作者代理人梳理原意，创作总监和三位作者示范改法，通讯作者统稿。可完全离线应用本地修改，或按授权调用写作团队。

## v0.7.2 · 摘要与插图

新版默认由三位作者独立构思，通讯作者帮助入选作者写清贡献。支持实验待补稿、引用与虚构描述校对，以及从论文范图到 Codex 制图的工作流。

[摘要协作](skills/academic-writer/references/collaborative-writing.md) · [插图制作](skills/academic-writer/references/figure-production.md) · [IAP 验证结果](docs/iap-v0.7.2-result.md)

一篇论文最值得让同行记住什么？先用证据选定答案，再安排每一节、每张图和每个关键句。

Academic Writer 将 Academic Humanizer v0.1.0 的表达修订能力融入论文工作流。写初稿时就写清楚，修改时保护科学含义；只想润色一段，也能直接使用。

[English](README.en.md) · [设计说明](docs/design.md) · [实战经验如何成为规范](docs/usage-lessons.md) · [科学叙事](docs/scientific-narrative.md) · [真实论文语料](docs/corpus-sources.md) · [验证记录](docs/validation.md) · [更新记录](CHANGELOG.md)

## v0.7.1 · 先让三位作者独立写摘要

可以直接说“根据正文重新构思英文摘要。给三位作者独立选题，主编匿名选一份。把需要调整正文的方案单列，保留原稿。”也可以指定必须回答的研究问题。只润色原句时仍走轻量编辑。

[使用与模型分工](skills/academic-writer/references/authorship.md) · [IAP 比较设计](docs/v0.7.1-trial.md) · [独立探索](docs/v0.7.1-exploration.md) · [试验结果](docs/iap-v0.7.1-result.md)。这是实验性摘要流程，尚未确立跨论文优势。

## 旧版全文项目的工作流程

```text
$academic-writer
这是一篇新论文。先读领域代表作，给我两到三个有实质差别的写法。
选出最有说服力的主线，把段落、图和实验放在一起设计。等我确认再逐章写。
```

| 环节 | 你会看到什么 |
|---|---|
| 构思 | 阅读覆盖、最有价值的发现和不同的叙事选择。全文、章节、原图和旧笔记分开统计 |
| 设计 | 核心主张、段落骨架、图表故事板、实验方案和从范文中提炼的风格 |
| 逐章写 | Scholar 找本节范例，主编执笔。Architect 先独立还原每段实际作用，再对照大纲。技术和图像问题按需复核 |
| 定稿 | 先处理科学分歧，再由独立的 Gemini medium 会话读干净稿，主编用 high 定稿。源文件、图注、图像和交付版分别检查 |

完整新稿默认在核心设计处等你确认。说“按这个方向直接写完”可以直写。概念图仍要等你确认具体预览，才重建 Draw.io。润色一段或继续改现有稿件可以直接做。

[角色协作](skills/academic-writer/references/review_protocol.md) · [项目调度与复核](skills/academic-writer/references/studio.md) · [版本对照盲评](tests/scientific_narrative_cases/observed/v0.6.0/review.md)

## 从哪里开始

安装后只需调用 `$academic-writer`，用自然语言说明材料和希望停在哪一步。已有项目保留原目录与已确认的决定。Academic Writer 独立管理角色、任务、决策及状态，可复用 Codex/AGY CLI 和不注入其他工作流的通用桥接设施，不启动或改写 Maverick 工作流。

| 需求 | 调用示例 | 工作范围 |
|---|---|---|
| 新论文 | 先研究同领域 10–20 篇代表作，给出段落骨架、每张图的任务和最值得补的实验，先不写正文。 | 核实版本和官方要求，记录实际读过的正文、看过的图，再决定写法和实验 |
| 续写与修改 | 按本周更新的数据继续改，保留已确认的结构，指出哪些旧判断需要重查。 | 查受影响的主张、公式、图表、摘要及结论，复用其余工作 |
| 局部编辑 | 只润色这两段英文，保留数据和引用，直接给干净稿。 | 保持作者声音，不建项目或启动整套流程 |

**主编兼任 Humanizer。** 起草就要写清同行为什么值得读下去，末轮再从干净稿复读。审查同时找夸大和埋没贡献的地方。以[虚构短文](tests/scientific_narrative_cases/observed/v0.5.0/manuscript.md)为例，换一种布光，总共多检出 8 个标记。真正值得写进标题的是浅痕多检出 11 个，深痕却少检出 3 个。它能帮助读者选择布光方式。

**旧版全文项目的六个角色。** Gemini high 负责主编、文献研究与论证设计，主编另用 medium 复读。Codex high 负责视觉设计、科学核查与异议审查，难题可为后两者选择 xhigh。仅主编整合正文。完整论文和已委派的修订角色必须按指定路由运行，除非作者明确调整。先探测现有登录与 CLI，再考虑 API。缺少指定路由时保留已完成工作并标记待完成，不自动使用宿主模型替代。[本机 Codex 调度与兼容桥接](skills/academic-writer/references/editorial-team.md)不需要为已登录的 Codex 另配 API key，但 CLI 仍会向已配置的模型服务发送授权材料。按实际会话和回执记录运行。

**图先在论文里看。** 概念图先选素材、写构图提示词、生成并审看预览，插回工作稿迭代。你确认该版后才重建可编辑 Draw.io。临时合成照片须标明 `Synthetic placeholder — replace` 并在定稿前替换。证据图只按真实数据和可复现脚本绘制。

**按项目续写。** 选择使用 `.academic-writer/` 时，工具按已登记文件的内容判断哪些检查需要重做。机器无法代替真实精读、作者确认或科学判断。原有的 `paper-context.md` 可继续用，不需要迁移。

[分阶段用法与模型调用](docs/workflow.md) · [完整写作流程](skills/academic-writer/references/paper-workflow.md) · [制图规范](skills/academic-writer/references/VISUAL_DOCTRINE.md) · [项目记录](skills/academic-writer/references/notebook.md)

## 继承的审查和修订能力

按需加载主张与证据审查、数学审计、迭代修订、复现与资源核查。初稿阶段建立证据链，审查阶段定位问题，修订阶段完成有依据的改动并核实，终稿阶段检查所有受影响位置。

| 能力 | 实际规范 |
|---|---|
| 核心主张矩阵 | 分开理论/文献、实际实现/研究过程、直接证据及支持状态；允许不适用、未检查和未解决 |
| 数学与方法审计 | 独立检查定义、维度、单位、代数、概率、秩、近似及边界；再核对实际代码和结论范围 |
| 有闭环的修订 | 问题按 P0–P4 分级，记录位置、依据、最小修正、核实办法及实际状态；同步摘要、正文、图注与回复 |
| 系统与资源贡献 | 认可经过验证的系统能力及可复用资源，核查“完整开源”“已复现”的实际依据 |
| 作者文体偏好 | 正文和图注默认禁用解释性括号、插入式长破折号和分号，保留数学、统计、引文与必要格式，可由用户覆盖 |
| 保真压缩 | 先消除重复，保留数学条件、评价口径、失败结果和影响结论的限制，再满足实际篇幅要求 |

审查记录只用于需要它的任务，不自动进入论文正文。局部润色仍直接交付改稿。规则区分科学通则、领域要求与作者偏好，不把同一清单强加给理论、质性、实证和资源论文。详见[经验到规范的设计](docs/usage-lessons.md)。

## 科学叙事基础（v0.3.0）

完整论文写作现在先确定科学问题、论证与证据组织，再进入成稿。研究材料即使来自版本记录、实验日志或软件测试，也要先回答：这项工作让读者知道了什么，依据是什么，适用条件是什么。

| 优先级 | 已实现能力 | 对写作的影响 |
|---|---|---|
| P0 | 科学问题提炼、概念化命名、论文叙事与信息分层 | 按研究问题组织正文，把研发历史与科研证据分开；保留影响解释的选择过程和失败结果 |
| P1 | 方法论证、实验组织、贡献分级、学术文体审查 | 解释设计为什么成立、比较回答什么问题；区分已证实贡献、待检验解释与支撑性实现 |
| P2 | 10篇真实论文的结构化语料、5类领域/研究配置、图表叙事、论文级回归材料 | 参考实际论证和图表功能；用完整稿及边界案例检查行为 |

“科学化”不会自动把观察改成定理、代码检查改成通用因果协议，或把几个检查点包装成独立训练重复。系统、数据集、软件可靠性研究也可以有成立的学术贡献；正文保留哪些实现细节，取决于它们对推断的作用。

语料包含8篇机器人学、2篇神经科学论文，期刊年份为2017–2021。每条记录包含真实来源、实际阅读版本、章节/图表定位与简短原创分析；不分发论文全文。五个配置为 robotics、neuroscience、biomedical、theoretical、empirical，其中生物医学配置的实例覆盖仍有限，理论/实证配置属于通用方法指导。详见[来源与范围](docs/corpus-sources.md)。

## 为什么是一个 Skill

安装后只有一个可调用入口：`academic-writer`。内部按任务读取参考模块，共用证据、术语和自然表达规则。用户不用记多个技能名，也不用先写一份流程配置。

| 你要做什么 | 交付什么 |
|---|---|
| 研究定位、提纲、文献综合 | 有证据依据的论证结构，缺口单列 |
| 撰写或修改章节 | 可直接使用的正文，必要的作者待答问题 |
| 去AI味、学术润色 | 自然准确的中英文表达；按需提供修改痕迹 |
| 学术翻译 | 保留主张、术语、限定条件与引用范围的译文 |
| 引用核查 | 文献身份、原文支持性、推论合理性分别判断 |
| 核心主张与创新性审查 | 精确主张、适用证据层、支持状态与具体缺口 |
| 数学与实现审查 | 已检查公式/代码定位、推导或运行依据、适用条件和未检查范围 |
| 开源与复现核查 | 实际可访问内容、结果来源链、已检查与真正执行的工作 |
| 论文图表 | 构图提示词和预览、确认后的可编辑源文件，或真实数据图及代码 |
| 模拟审稿 | 问题位置、依据、严重性、最小修改、核实办法；默认只审阅 |
| 返修与回复 | 对应真实修改的逐条回复，未完成工作明确标记 |
| 投稿检查 | 对照目标期刊当前官方要求的具体核查结果 |

“去AI味”按写作质量处理：减少空话、含混指代、重复句式和不必要的自我辩护，保留有用术语与科学限定。它不判断作者身份，不生成“AI 概率”，不承诺检测器分数。

## 安装到本地 Codex

需要 Git 和 Python 3.9+；工具只使用 Python 标准库。先确保本地 Git 可以访问这个仓库。

```bash
git clone https://github.com/Printeger/academic-writer.git
cd academic-writer
python3 tools/install.py --user
```

默认安装到 `~/.agents/skills/academic-writer`。也可以仅安装到某个现有论文项目：

```bash
python3 tools/install.py --project /absolute/path/to/paper-project
```

项目模式使用该目录下的 `.agents/skills/academic-writer`。先预览安装位置可加 `--dry-run`；自定义技能目录可用 `--dest /absolute/path/to/skills`。

更新已有的受管理安装：

```bash
git pull --ff-only
python3 tools/install.py --user --update
```

项目级更新继续传入同一 `--project` 路径。安装器识别相同版本，并在更新前检查文件哈希；遇到本地修改或非受管理目录时保留现场，提示你先处理差异。

上述本地技能路径与调用方式依据 [OpenAI 官方 Build skills 文档](https://learn.chatgpt.com/docs/build-skills)，核查于 2026-11-29。宿主若使用不同发现机制，应把整个技能目录交给其安装器。这里的 Python 安装器只处理文件安装，不替宿主运行模型或配置联网工具。

## 最常用的调用

在 Codex CLI/IDE 中使用 `$academic-writer`。ChatGPT 的技能选择器使用 `@` 选择 **Academic Writer**。下面的 `draft`、`polish` 等不是真实子命令，不记也能用。

### 1. 写论文初稿

```text
$academic-writer
根据这些实验日志、方法说明和数据写完整英文论文。
先核对目标期刊要求，精读相关论文并看原图，定好骨架、图和实验再完成正文。
解释必要设计的理由，按实验要回答的问题组织结果。
把研发记录放到合适位置；缺少的证据列为作者问题。
```

已有确认过的设计会继续沿用。若希望跳过新论文的核心设计确认，请明确说“直接写完”。也可只请求 Results、Discussion 或某一章节。

### 2. 只润色一段

```text
$academic-writer
下面这段中文太像模板了。只改表达，不动观点、数据和方法。
给我改稿，以及“原文—改文—原因”的修改表。
```

没有要求改科学内容时，不会用“润色”替作者重新下结论。已有清楚句子可以原样保留。

### 3. 中文交流，英文正文

```text
$academic-writer
润色下面的英文引言，正文保留英文，说明用中文。
保留术语和引用，不用宏大的背景句开头。
```

### 4. 审稿与返修

```text
$academic-writer
先审阅这份稿件，核对关键主张、公式、实际实现与实验依据。
按问题影响排序，完成有依据的稿件修订，并写英文逐条回复。
同步摘要、贡献、图表图注与结论，列出实际核实结果和仍未解决的问题。
每条回复对应真实修改位置；没做的实验不能写成已经完成。
```

只说“审阅”时默认只给意见；说“审阅并修改”时继续完成修改，不重复请求授权。

### 5. 核查引用

```text
$academic-writer
核查讨论中这5处引用：文献是否真实、原文是否支持这句话、推论是否过度。
给原文定位；打不开全文的地方明确标为未完成。
```

DOI 能解析不等于句子有依据。检索不到、服务出错或全文受限也不等于文献虚构。

### 6. 图表与投稿

```text
$academic-writer
用这份CSV制作支持结果段的图，保留绘图代码和数据处理说明，导出SVG与PNG。
```

```text
$academic-writer
按目标期刊当前官方作者指南检查这份最终稿，列出已检查和未完成项。
```

绘图、全文检索、Word修订与LaTeX编译由宿主可用工具执行；缺少访问或工具时说明具体未完成项。

### 7. 独立数学与证据审查

```text
$academic-writer
只审查这份方法与实验材料，暂不修改原稿。
独立核对关键公式、成立条件和实际实现，区分局部性质与全局结论。
给核心主张与证据对照，以及有位置、依据、最小修正和核实办法的意见。
说明实际检查了什么；没有提供的代码或数据保持未解决状态。
```

核查公式与代码不等于重新训练或重做实验。修改论文不会自动授权改变研究方法或替换已有结果。

### 8. 继续一轮修改

```text
$academic-writer
基于最新稿和上一轮问题记录继续修改，复用已确认决定。
先处理会改变结论的问题，核实对应修改后再更新状态。
正文先保证逻辑和数学条件完整，随后压缩到我指定的篇幅。
```

## 工作量随任务变化

**一段话：** 读上下文 → 改写 → 比对事实与范围 → 交付。没有必填表格。

**整篇论文或重大重构**会先核对目标和材料，研究同行范文，再设计主张、段落、图表和验证计划。写作中保持母稿与投稿稿可追溯，数据或论证变化时回到受影响的决策。

**连续修订：** 固定本轮稿件和依据 → 处理关键问题 → 修改依赖位置 → 实际核实 → 区分已解决与仍需研究的工作。审查用 P0–P4 表示问题后果，与开发路线图中的 P0/P1/P2 分开。

**重新组织一篇工程味较重的稿件：** 直接说“重构为围绕科学问题的论文，允许调整章节与篇幅”。仅说“润色”时会保留原有科学内容；表达修改与研究论证修改有不同授权范围。

## 目录与实现

| 路径 | 用途 |
|---|---|
| `skills/academic-writer/SKILL.md` | 唯一入口、任务路由与科学含义保护 |
| `skills/academic-writer/references/` | 科学论证、任务与语言模块，按范围读取 |
| `skills/academic-writer/profiles/` | 5类领域/研究配置及可覆盖的简明作者文体偏好 |
| `skills/academic-writer/corpus/` | 真实论文来源、定位、叙事与图表分析 |
| `skills/academic-writer/assets/` | 可选项目记录、审查修订记录与回复模板 |
| `skills/academic-writer/scripts/paper.py` | 记录项目阶段、阅读覆盖及需要复核的工作 |
| `skills/academic-writer/scripts/role.py` | 本地准备角色任务或显式委派文本任务 |
| `skills/academic-writer/scripts/codex_dispatch.py` | 复用已登录 Codex CLI 运行三位独立专家，保存实际回执，不自动降级 |
| `scripts/coordinator.py`、`workflow_state.py`、`routing.py` | 按阶段准备简报、执行获授权的委派、核对实际回执与版本依赖 |
| `scripts/prose_lint.py`、`figure_review.py`、`quality_gate.py` | 分别检查正文、图像和交付记录。脚本都在 `skills/academic-writer/` 内 |
| `skills/academic-writer/scripts/manuscript_check.py` | 只读文字比较 |
| `tools/install.py` | 用户级、项目级、自定义目录安装与更新 |
| `tools/validate_package.py` | 包结构、引用路径、元数据和Python语法检查 |
| `tools/eval_cases.py` | 分离任务输入和评阅标准；登记输出文件哈希 |
| `tests/scientific_narrative_cases/` | 11 个完整稿、跨领域、数学审查、迭代修订、局部润色等合成案例 |

## 交付前检查

```bash
python3 skills/academic-writer/scripts/prose_lint.py /path/to/main.tex --json
python3 skills/academic-writer/scripts/figure_review.py --root /path/to/paper
python3 skills/academic-writer/scripts/quality_gate.py --root /path/to/paper
```

第一条可以独立检查中英文正文和图注，定位解释性插入、工程残留和需要复读的表达。后两条用于有项目记录的完整流程。检查记录会随文件变化过期。程序不能确认论文质量、代替作者同意或证明外部模型身份。用法见[项目操作说明](skills/academic-writer/references/studio.md)。

## 可选文字比较器

```bash
python3 skills/academic-writer/scripts/manuscript_check.py revised.md --compare original.md
python3 skills/academic-writer/scripts/manuscript_check.py manuscript.tex --json
```

仅处理 UTF-8 的 `.md`、`.txt`、`.tex`，不修改输入，不联网。可提示待补标记及数字、单位、公式、引用键、DOI和部分语义敏感词的变化。

退出码：`0` 没有命中已配置规则；`1` 有待复核信号；`2` 输入错误。**返回0不证明语义未变。** 同一组数字在两个群体之间调换，可能完全不触发多重集比较；引用存在与支持性也必须另外核查。

DOCX/PDF应先由合适工具提取文字。此检查器不代替修订、排版检查或科学审查。

完整重构允许有依据地取舍与搬移信息，数字移出正文可能触发差异提示。应核查该信息的作用与去向，不能为了让检查器返回0而把全部日志塞回论文。

## 开发验证

```bash
python3 tools/validate_package.py
python3 -m unittest discover -s tests -v
python3 tools/eval_cases.py list
python3 tools/eval_cases.py show mobile-navigation
```

将 `show` 的任务与原始材料交给新上下文中的写作者；成稿后，在另一个上下文用 `review` 的标准审阅。不要把评阅答案提前给写作者。`check` 只核对交付物存在、编码及哈希，不评估科学质量。

实际执行范围、输出与评阅结论见 [验证记录](docs/validation.md)。区分包结构、脚本测试、模型执行与真实学术效果；少量案例不构成独立学术验证。

## 来源与许可

在用户提供的 Academic Humanizer v0.1.0 基础上重组工作流，研究了 DELONG-L、KalarisLabs、WenyuChiou、2XUID、CaseCoding 以及 Humanizer-zh。采用与舍弃的具体机制、固定提交与文件哈希均见 [来源记录](docs/source-review.md)。未整包复制这些项目。

原创实现使用 [MIT License](LICENSE)。来源材料的许可边界见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)，其中明确区分2XUID的整体许可缺失与第三方材料条款。
