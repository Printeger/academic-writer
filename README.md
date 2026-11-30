# Academic Writer

**v0.3.0 · 从科学问题到完整论文，一个入口支持中英文论证、自然表达、图表与审稿返修。**

Academic Writer 将 Academic Humanizer v0.1.0 的表达修订能力融入论文工作流。写初稿时就写清楚，修改时保护科学含义；只想润色一段，也能直接使用。

[English](README.en.md) · [设计说明](docs/design.md) · [科学叙事改造](docs/scientific-narrative.md) · [真实论文语料](docs/corpus-sources.md) · [验证记录](docs/validation.md) · [更新记录](CHANGELOG.md)

## v0.3.0 改变了什么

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
| 论文图表 | 可编辑源文件/代码、导出图、数据与处理说明 |
| 模拟审稿 | 问题位置、依据、影响与最小有效修改；默认只审阅 |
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
请先确定核心科学问题、贡献及证据组织，再完成正文。
解释必要设计的理由，按实验要回答的问题组织结果。
把研发记录放到合适位置；缺少的证据列为作者问题。
```

无需手动依次调用多个模块。已有充分论证时会复用；材料允许继续写作时不会停在提纲等待审批。也可只请求 Results、Discussion 或某一章节。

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
先审阅这份稿件，再按有证据支持的意见修改，并写英文逐条回复。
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

## 工作量随任务变化

**一段话：** 读上下文 → 改写 → 比对事实与范围 → 交付。没有必填表格。

**整篇论文或重大重构：** 科学问题 → 方法与论证 → 实验/证据组织 → 正文与补充信息取舍 → 成稿与图表 → 全文文体审查。复用已有项目记录；必要时仅增加一个 `paper-context.md`，记录关键决定、术语与未决事实。

**重新组织一篇工程味较重的稿件：** 直接说“重构为围绕科学问题的论文，允许调整章节与篇幅”。仅说“润色”时会保留原有科学内容；表达修改与研究论证修改有不同授权范围。

**Maverick：** 现有角色负责研究判断和协作，Academic Writer 提供共同写作能力。见 [接入约定](skills/academic-writer/references/maverick.md)。它不绑定某个 Maverick 版本，也不需要另建一个人格。

## 目录与实现

| 路径 | 用途 |
|---|---|
| `skills/academic-writer/SKILL.md` | 唯一入口、任务路由与科学含义保护 |
| `skills/academic-writer/references/` | 科学论证、任务与语言模块，按范围读取 |
| `skills/academic-writer/profiles/` | 机器人、神经科学、生物医学、理论与实证配置 |
| `skills/academic-writer/corpus/` | 真实论文来源、定位、叙事与图表分析 |
| `skills/academic-writer/assets/` | 可选项目记录与返修模板 |
| `skills/academic-writer/scripts/manuscript_check.py` | 只读文字检查器 |
| `tools/install.py` | 用户级、项目级、自定义目录安装与更新 |
| `tools/validate_package.py` | 包结构、引用路径、元数据和Python语法检查 |
| `tools/eval_cases.py` | 分离任务输入和评阅标准；登记输出文件哈希 |
| `tests/scientific_narrative_cases/` | 完整稿、跨领域、理论、可靠性、局部润色和实验组织案例 |

## 可选文字检查器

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
