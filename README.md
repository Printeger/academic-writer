# Academic Writer

**v0.2.0 · 一个入口，完成中英文学术写作、自然表达、引用核查与审稿返修。**

Academic Writer 将 Academic Humanizer v0.1.0 的表达修订能力融入论文工作流。写初稿时就写清楚，修改时保护科学含义；只想润色一段，也能直接使用。

[English](README.en.md) · [设计说明](docs/design.md) · [来源与取舍](docs/source-review.md) · [验证记录](docs/validation.md)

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
根据这些研究材料写英文 Results 和 Discussion。
先区分已有结果和计划中的分析；不要补数据。
正文自然、简洁，缺少的证据放在作者待答问题中。
```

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

**整篇论文或长期返修：** 复用已有项目记录；必要时仅增加一个 `paper-context.md`，集中记录研究问题、重要主张的证据、术语和待解决问题。不强制为每句话建台账。

**Maverick：** 现有角色负责研究判断和协作，Academic Writer 提供共同写作能力。见 [接入约定](skills/academic-writer/references/maverick.md)。它不绑定某个 Maverick 版本，也不需要另建一个人格。

## 目录与实现

| 路径 | 用途 |
|---|---|
| `skills/academic-writer/SKILL.md` | 唯一入口、任务路由与科学含义保护 |
| `skills/academic-writer/references/` | 12个按需读取的任务/语言模块 |
| `skills/academic-writer/assets/` | 可选项目记录与返修模板 |
| `skills/academic-writer/scripts/manuscript_check.py` | 只读文字检查器 |
| `tools/install.py` | 用户级、项目级、自定义目录安装与更新 |
| `tools/validate_package.py` | 包结构、引用路径、元数据和Python语法检查 |
| `tests/` | 工具集成测试与合成行为案例 |

## 可选文字检查器

```bash
python3 skills/academic-writer/scripts/manuscript_check.py revised.md --compare original.md
python3 skills/academic-writer/scripts/manuscript_check.py manuscript.tex --json
```

仅处理 UTF-8 的 `.md`、`.txt`、`.tex`，不修改输入，不联网。可提示待补标记及数字、单位、公式、引用键、DOI和部分语义敏感词的变化。

退出码：`0` 没有命中已配置规则；`1` 有待复核信号；`2` 输入错误。**返回0不证明语义未变。** 同一组数字在两个群体之间调换，可能完全不触发多重集比较；引用存在与支持性也必须另外核查。

DOCX/PDF应先由合适工具提取文字。此检查器不代替修订、排版检查或科学审查。

## 开发验证

```bash
python3 tools/validate_package.py
python3 -m unittest discover -s tests -v
```

合成写作案例与实际观察见 [验证记录](docs/validation.md)。区分包结构检查、脚本测试、模型执行案例和实际论文效果；本仓库不把少量样例包装成独立学术验证。

## 来源与许可

在用户提供的 Academic Humanizer v0.1.0 基础上重组工作流，研究了 DELONG-L、KalarisLabs、WenyuChiou、2XUID、CaseCoding 以及 Humanizer-zh。采用与舍弃的具体机制、固定提交与文件哈希均见 [来源记录](docs/source-review.md)。未整包复制这些项目。

原创实现使用 [MIT License](LICENSE)。来源材料的许可边界见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)，其中明确区分2XUID的整体许可缺失与第三方材料条款。
