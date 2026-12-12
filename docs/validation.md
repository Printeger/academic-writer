# v0.6.0 验证记录

2026-12-12。以 GitHub `main` 的 `f277e1b516a49bf8cc43af856549d43c891efbf8` 为基线，逐个核对 157 个文件后开发。以下区分软件行为、试写表现和没有验证的部分。

## 功能与升级

用 Python 3.12.16 运行包校验、技能格式校验和 **78 项离线测试**。从 v0.5.1 的 47 个文件按安装器原路径更新到 v0.6.0 的 55 个文件，重复更新未发现差异。用更新后的安装副本初始化论文记录，启动调度器并读取待办，随后再次检查文件一致性。

```bash
python3 -B tools/validate_package.py
python3 -B -m unittest discover -s tests -v
python3 -B tools/eval_cases.py show pulse-window
python3 -B tools/eval_cases.py review pulse-window
```

- 测试涵盖角色方向、简报隔离、设计决策、按章参与、反向大纲、独立复读、旧回执重放、模型不符、缺少授权和变更后的复查。使用本地模拟程序和合成回执，未调用真实双供应商服务。
- 初测发现多文件 TeX 阅读顺序、视觉审查缺少页面和已关闭问题因措辞变化无法复核的风险。已按正文插入位置组装文本，对需要版面的环节检查附件，增加原结论仍有效时的复核路径。
- 旧笔记的正文与图像记录需标明来自本项目的研读，才能计入目标。测试包含真实阅读与旧笔记的计数区分、工程残留、图注和摘要、标点例外过期、关键构图重复、作者对特定预览的确认及 Draw.io 结构。脚本只能检查可观察的格式与文件依赖。
- 独立性测试保留外部项目目录哨兵并试图把它作为论文证据，核查拒绝和目录不变。已去除按文档中是否出现另一个工具名称判断隔离性的旧断言。

## 同材料的整篇短论文对照

[原始任务](../tests/scientific_narrative_cases/inputs/pulse-window/TASK.md)要求把虚构实验初稿改成完整英文短论文并画一张 88 mm 证据图。两个独立的新会话只获得各自版本的技能和完全相同的材料，使用当前宿主默认模型。两者均限单会话，不外查或启动多模型工作流。独立评阅会话只获得研究输入、两个匿名稿和原图，在评阅前复核了最后两句调整后的稿件。评阅未获版本映射、脚本或交接说明。

| 匿名稿 | 所用版本 | 保留的原始成果 |
|---|---|---|
| cedar | v0.5.1 | [论文](../tests/scientific_narrative_cases/observed/v0.6.0/cedar/manuscript.md) · [图](../tests/scientific_narrative_cases/observed/v0.6.0/cedar/figure.png) · [脚本](../tests/scientific_narrative_cases/observed/v0.6.0/cedar/plot.py) |
| orchid | v0.6.0 开发版 | [论文](../tests/scientific_narrative_cases/observed/v0.6.0/orchid/manuscript.md) · [图](../tests/scientific_narrative_cases/observed/v0.6.0/orchid/figure.png) · [脚本](../tests/scientific_narrative_cases/observed/v0.6.0/orchid/plot.py) |

两份稿件都识别出汇总表里的配对计数与测量时序冲突，都未擅自改表。用原始 CSV 和 Matplotlib 3.10.8 分别重跑两份脚本，重建的 PNG 逐字节匹配。可将 [paired.csv](../tests/scientific_narrative_cases/inputs/pulse-window/paired.csv) 与对应的 plot.py 放入单独空目录后运行 `python3 plot.py`。不同字体或绘图库可能改变输出。两份文字的源文件扫描均未报出待处理项，这没有区分两份稿件的优劣。

[完整匿名评阅](../tests/scientific_narrative_cases/observed/v0.6.0/review.md)认为新版对原理、差值与分母交代得更清楚，旧版的结果顺序和零值图示更好，综合略倾向旧版。两稿没有明显的科学准确性差距。评阅指出了局部返工项，未实际测量作者耗时。新版据此补充三项要求，关键限制紧邻对应结果，区分汇总矛盾与已定位的个体错误，零值与缺失值要一眼可辨。[存档指纹](../tests/scientific_narrative_cases/observed/v0.6.0/artifacts.json)保留试写原样，未用评阅后的改稿替换原稿。

这是一次单模型环境下的成稿对照，写作时 v0.6.0 仍在开发，尚未完成最后的项目检查集成。该例测的是短文改写与数据制图。它没有验证最终版本在真实 Gemini 与 Codex 上的协作效果，没有进行真实新课题的 10–20 篇精读、实物印刷、生成式概念图或作者确认后的实际 Draw.io 重建。未在用户的论文或其他工作流中运行。单例不能证明哪一版普遍更好。

---

# v0.5.0 验证记录

2026-12-10。新版从 GitHub main 的 `7d713133a7d85f3f12b246fef046e7df33ae72df` 开始，修改前比对了 134 个文件的 Git 对象哈希。保留 [v0.4.0](validation-v0.4.0.md)、[v0.3.0](validation-v0.3.0.md) 和 [v0.2.0](validation-v0.2.0.md) 的历史记录。

## 结构与离线测试

使用 Python 3.12 执行，工具要求 Python 3.9 及以上。实际技能目录通过 quick_validate，分发目录有 1 个入口、28 个按需参考模块和 4 个脚本。保留已有的 10 篇范文记录，未扩充或冒充新课题的实读样本。

```bash
python3 -B tools/validate_package.py
python3 -B -m unittest discover -s tests -v
python3 -B tools/eval_cases.py show active-edition
python3 -B tools/eval_cases.py review active-edition
```

**38 项离线测试通过。** 覆盖安装与更新、文本检查、包链接、案例隔离、项目记录、语料去重、正文与原图覆盖、数据更新导致的复查、预览版本与内容变化、合成图限制，以及角色路由。测试在含另一套工作流状态的临时项目中建档，核对独立目录和既有状态保持不变。未改动其他工作流。

首次全量执行中，四项临时小型包测试因旧归档链接指向未复制的文档而失败。小型样例现只复制输入与评阅规则，另有一项对分发仓库及历史归档的完整检查。原有评阅档案仍保留，旧版本的链接指向相应历史文档。

角色测试使用本地模拟程序。验证五个独立任务并发、主编在收到全部结果后统稿、失败保留部分输出、缺少授权时不发起调用。内置 API 适配器以模拟 HTTPS 响应检查字段、错误、超时、密钥隔离与返回模型。**未调用线上 Gemini 或 OpenAI API**，没有验证特定账户、模型可用性、真实费用或跨模型效果。

另在临时目录重建与 GitHub v0.4.0 一致的 39 个文件，逐文件检查哈希后走安装器的正常安装、升级和重复升级路径。v0.5.0 的 46 个文件与分发目录一致，旧接入文件已经移除。通过新安装目录实际执行项目初始化和离线六角色预览。

## 从原始材料独立写作与复核

[active-edition 任务](../tests/scientific_narrative_cases/inputs/active-edition/TASK.md)为原创虚构案例。写作者在新上下文中仅获得开发中的技能和该任务的原始材料。另一模型上下文在输出固定后才收到材料、成稿与七项评阅问题。版本目录名可见，未作版本盲测。两次运行都使用当前宿主，未指定异构模型。评阅中 `material/` 指[案例输入目录](../tests/scientific_narrative_cases/inputs/active-edition/)。

- [英文全稿](../tests/scientific_narrative_cases/observed/v0.5.0/manuscript.md)保留当前短文的栏目，从更正后的配对数据算出浅痕增加 11 次命中、深痕减少 3 次，保留方向相反的发现。
- [中文交接和构图提示词](../tests/scientific_narrative_cases/observed/v0.5.0/handoff.md)区分改版预览与已批准旧稿，要求重画证据图，未宣称看过缺失的图件或排版。
- [独立模型评阅](../tests/scientific_narrative_cases/observed/v0.5.0/review.md)对七项问题逐条给出依据，指出可进一步明确要检查哪份导出件。已据此完善制图交接规范，保留首次原文。[输入、输出和评阅指纹](../tests/scientific_narrative_cases/observed/v0.5.0/artifacts.json)使用 SHA-256。
- 开发中另做两次短方案试写。首例说明了调参数据不能充当独立测试，遗漏主图和文献覆盖。补充简短方案指引后，另一题的回答包含主图、独立对照和未查文献的说明。两个题目不同，这只是迭代观察。

单例评阅不证明普遍文风改善。未在用户原稿上重跑整篇写作，未实际出图、转 Draw.io、编译投稿稿或完成一个新课题的 10–20 篇跨文献阅读。脚本检查记录及依赖，不认证阅读真实性、科学结论、审批真实性或投稿资格。


## v0.5.1 — 2026-12-12 路由修复验证

- 新增原生 Codex CLI 调度器与七项离线模拟测试。测试覆盖 doctor、未授权、登录失败、角色与 high/xhigh 参数、错误及模型不符时不替代、其他工作流目录拒绝作为证据、状态隔离。测试使用模拟 CLI 与最小角色配置，共 7 项通过。
- 此环境没有登录用户的 Codex 或 AGY 客户端，未执行真实模型调用。尚未验证用户安装的 CLI 对隔离参数、具体模型和推理档位的真实支持。doctor 不是模型探针，使用无敏感材料的本机 smoke test 后才能报告实际运行。
- 本次仅修复路由。历史 v0.5.0 的验证保持原样，不把本次新增测试计入历史测试总数。未修改论文或 Maverick 仓库，未将论文内容发送给外部模型。
