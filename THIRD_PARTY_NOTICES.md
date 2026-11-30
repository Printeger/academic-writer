# Third-party notices / 来源与许可说明

Last inspected / 最后核查：**2026-11-29**。

v0.3.0 论文语料与新增原创模块核查：**2026-11-30**。上游技能项目的固定版本记录仍保留其原核查日期。

## 本仓库的原创内容

本仓库原创编写的规则、组织结构、文档、示例和工具实现，按根目录 [MIT License](LICENSE) 发布。本次实现以用户提供的 Academic Humanizer v0.1.0 为集成输入，并研究了下列公开项目。公开项目用于比较设计与一般编辑方法，没有将其代码、整套技能、大段 prompt、私人作者例文或第三方文章打包到本仓库。

来源材料**不会因为被本文件列出而变成 MIT 许可**。这里的致谢不授予来源文件的新权利，不改变其原有条款，也不表示原作者认可或参与本项目。若今后实际加入第三方内容，应针对所加入的文件保留适用的版权和许可，并更新此说明。

## 已核查的公开来源

### DELONG-L / Academic-Paper-Skills

- 项目：[Academic-Paper-Skills](https://github.com/DELONG-L/Academic-Paper-Skills)
- 许可：[MIT LICENSE，核查版本](https://github.com/DELONG-L/Academic-Paper-Skills/blob/827e13e2299c0a15d397ce095bc548817a2cf3cb/LICENSE)
- 原许可署名：Copyright (c) 2026 DELONG-L。
- 参考方向：职责划分、证据到结果的写作流程、引用整合、减少重复自辩和风格记录。

### KalarisLabs / research-agent-skills

- 项目：[research-agent-skills](https://github.com/KalarisLabs/research-agent-skills)
- 许可：[MIT LICENSE，核查版本](https://github.com/KalarisLabs/research-agent-skills/blob/28c7166961126d29363471e29d3bec9008997724/LICENSE)
- 原许可署名：Copyright (c) 2026 Kalaris Labs。该项目还提示查看其第三方说明；根 MIT 不是对所有外部引用材料的统一许可。
- 参考方向：科学主张与证据对应、元数据和支持性分开核查、自然学术表达、审稿问题结构和返修完成状态。

### WenyuChiou / academic-writing-skills

- 项目：[academic-writing-skills](https://github.com/WenyuChiou/academic-writing-skills)
- 许可：[MIT LICENSE，核查版本](https://github.com/WenyuChiou/academic-writing-skills/blob/1077a61452232af0e9b22041b980da4d9073dd53/LICENSE)
- 原许可署名：Copyright (c) 2026 Wenyu Chiou。
- 参考方向：中英文写作、术语与当前稿件状态、关联位置一致性、只读审阅和实际交付检查。

### 2XUID / academic-research-writing

- 项目：[academic-research-writing](https://github.com/2XUID/academic-research-writing)
- 已核查说明：[THIRD_PARTY_NOTICES.md，核查版本](https://github.com/2XUID/academic-research-writing/blob/8c52f9c62e451d91da66d0b8c3dd0e9f8d1a8520/THIRD_PARTY_NOTICES.md)
- 许可观察：本次核查的仓库树未发现覆盖整个包的独立 `LICENSE` 文件。其第三方说明列有多个 MIT 来源，并说明部分 ARS 适配材料来自 Cheng-I Wu 的 [CC-BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) 许可材料，相关适配内容仍受来源条款约束。**本项目不将该仓库整体视为 MIT。**
- 参考方向：一般性的最小必要工作流，以及文献身份、句子支持性、推论合理性分开判断的设计思想。
- 使用边界：没有复制该项目的工作流文字、ARS 适配内容、脚本或私人作者例文；本项目独立表述自身规则，不对该来源作重新许可。

### CaseCoding / academic-writing-skill

- 项目：[academic-writing-skill](https://github.com/CaseCoding/academic-writing-skill)
- 许可：[MIT LICENSE，核查版本](https://github.com/CaseCoding/academic-writing-skill/blob/37e2e242bbc011d8791a4df1ee5bc074557063d3/LICENSE)
- 原许可署名：Copyright (c) 2026 CaseCoding。
- 参考方向：按任务路由的单入口、论证和证据优先、分项返修、结果报告和局部润色。
- 未纳入该项目的引用检索脚本或其文件路径安排。

### op7418 / Humanizer-zh

- 项目：[Humanizer-zh](https://github.com/op7418/Humanizer-zh)
- 许可：[MIT LICENSE，核查版本](https://github.com/op7418/Humanizer-zh/blob/f4518a8eab97b8bfebc66a89d34320a89bef6930/LICENSE)
- 原许可署名：Copyright (c) 2026 歸藏。
- 参考方向：保留意义和作者声音；将模板化表达视为诊断线索；允许保留合理连接词、被动句和列举；不为具体化而编造事实。
- 本包没有直接复用该仓库的代码、完整清单或教学示例；它是思想来源，不据此将本包描述为对其代码的直接派生。

## 用户提供的集成输入

`academic-humanizer-v0.1.0.zip` 是用户为本次整合提供的版本，归档未附独立 `LICENSE` 文件。本次工作延续其语义保护、中英文表达和局部编辑设计，并扩展论文工作流。它是本次任务的集成输入；本文件不据此替其引用的其他项目或作者授予新许可。

原归档 SHA-256：`455d728219d0b5372fcae462136858382e5736880c324057305b7555bbf622fe`。

## 可追溯记录

实际读取的提交、路径、Git blob SHA、用户输入的 SHA-256，以及每项采用或不采用的理由，见 [docs/source-review.md](docs/source-review.md)。上游项目的声明、内部 benchmark 或示例不构成本项目的性能验证。本项目没有关于作者身份识别、AI 检测通过率或学术结果正确率的保证。

## v0.3.0 的真实论文实例

[corpus/manifest.json](skills/academic-writer/corpus/manifest.json)保存书目信息、原始来源链接、阅读定位和简短原创编辑分析。论文作者、题名、年份、期刊及DOI均在记录中署明；实际阅读版本与范围见[语料来源说明](docs/corpus-sources.md)。

论文、图像、出版排版与第三方数据保留各自权利和许可，未因本包MIT许可而重新授权。本包不分发出版社PDF、下载全文、原图或大段原文。方法指导引用的研究论文同样仅作为已署名来源，不代表其作者参与、认可或验证本skill。

新回归材料是原创合成示例，不是真实研究发现；私人原稿与其数据不属于可分发语料。
