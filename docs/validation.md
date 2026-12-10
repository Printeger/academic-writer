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
