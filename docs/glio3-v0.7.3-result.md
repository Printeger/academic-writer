# Academic Writer 0.7.3 · GLIO3 实测

2026-12-13。开发基线 294640d，交付代码 a8d110b，分支 dev/v0.7.3-revision。[验收合同](v0.7.3-trial.md) · [改稿入口](../skills/academic-writer/references/manuscript-revision.md)。Python 3.12.3，AGY CLI 1.5.30，pdfLaTeX，PyMuPDF 1.25.5。版本号对应本地代码和可安装包。没有修改全局安装、已有 GLIO3 稿件或远端。

**结论**　v0.7.3 已经可以从已有源文件生成可比较、可恢复、可编译的修订稿。GLIO3 的主要变化是先讲卫星观测为什么能纠正全球位置却可能干扰惯性偏置估计，再用城市峡谷、桥面和隧道说明何时应允许反馈。新版本仍需要合稿。三位主笔交回的摘要、架构开头和结论全部比原稿长。

## 原稿选择

在用户给定目录中以 Paper2_TRO_GLIO3_LaTeX.pdf 为原文，使用 GLIO3_LaTeX.zip 中按 PDF 复原的可编辑稿。原 PDF 的 SHA-256 是 8297505a5a212cea34613e3328cd2577d149d9870dd0f4ff719b2d1795632fb9，ZIP 是 68ef6f6e30842852b216572a767df584e7424d7bc53dfeb953e06f2c86f280a3。未用 GLIO3_revised 或已有 latex 工作树代替原文。复原稿通过随包独立校验，20 页、753 个表格数字片段及 1181 次小数出现均与原 PDF 的对应检查一致。复原不保证逐字符相同。

## 工作包及结果

| 工作 | 结果 | 可复核的行为 |
|---|---|---|
| W0–W2 分流、原意和构思 | PASS | 原作者代理人先读，创作总监与三位作者独立举例，通讯作者逐项提出修改方向。实际写作链路没有 Scientist、Skeptic、Rival、答辩或录用裁决 |
| W3–W4 主笔和合稿 | PASS，含主会话编辑 | 阅读摘要、六节正文、表格和浮动对象。主持会话确定 12 个范围，三位主笔共交 11 个初稿。保留符号约定并采纳通讯作者对投影段的保留建议，最终改变 7 个文件中的 10 处。原定保留的 4 点贡献、所有结果表、标题、引文键和推导保持不变 |
| W5 读图 | PASS，限定原有图文 | 设计者实际查看图 1、图 2 和原排版页。图 1 改为沿局部位姿输出、单向里程计边、后端对齐和受控反馈解释数据流。全部原图文件逐字节保留。本轮没有重绘原图 |
| W6 比较和恢复 | PASS | 125 项测试通过，其中 15 项改稿专项也在解压包通过。原先的两种漏检均已复现并覆盖。逐句检查数字组合变化，递归比较 TeX 引用的子文件。跨公式换行、花括号、命令分词、区间、负号、百分号和范围越界另有用例。0.7.1 和 0.7.2 的历史 IAP 回放通过 |
| W7 实稿交付 | PASS | 本地模式仅改引言和架构开头，解包后 51 个文件逐一核对。深度改稿用补丁从原包独立重建全部改动，输出 20 页并逐页渲染，29 个公式编号、10 张图、11 张表、2 个算法、42 条文献及 753 个表格数字片段通过检查。可编辑包在新目录独立编译，PDF 排版文本与交付版相同 |
| W8 跨论文泛化 | OPEN | 本轮按用户指定测试一篇已有论文。未对第二篇做深度改稿，未做真人评价或 Word 修订模式测试 |

## 真实执行及编辑责任

角色按配置路由。原作者代理人使用 Neon high，创作总监和通讯作者使用 Neon xhigh，发现、发明、叙事作者分别使用 Neon high、Hydrogen high、Neon medium。图稿设计和出处校对使用 Neon high。模型名可查回执，强度按请求记录。11 个写作会话累计 1771.4 秒，另有 1 次 80.4 秒的读图会话。并行时段有重叠。仅通讯作者首次规划就耗时 595.1 秒。后续衔接阅读只发送计划、原改段落和相邻四行，出处校对仍读取完整指定材料。调用慢是本轮明确的成本问题。首轮全套回归有 1 处旧接口文案兼容失败，恢复说明后重测通过。测试环境缺少 PyMuPDF，独立目录补齐后原稿校验通过。

原作者、主笔和通讯作者的贡献见私有记录 writing-record.md。主会话对 11 项候选全部进行了选择、合并、还原或编辑。三版按空白分词的词数如下，含 LaTeX 标记。

| 段落 | 原文 | 主笔初稿 | 最终稿 |
|---|---:|---:|---:|
| 摘要 | 273 | 318 | 214 |
| 引言开头 | 116 | 154 | 183 |
| 架构开头 | 36 | 136 | 68 |
| 环境切换动机 | 97 | 180 | 137 |
| 结论 | 191 | 298 | 214 |

初稿把 Whampoa 的对照数字提前放进方法，且图注新增多项公式和引用。主会话保留数据流解释，把比较留在实验节。通讯作者和 Scholar 对合稿给出意见后，主会话进一步区别 UrbanNav-HK 四条序列与另外的 PolyU Campus，区分已有文献的 F2M 分析与本稿的架构消融，统一里程计边的称呼。这些末轮文字修订经过本地核对，没有冒充团队再次通读。摘要中的 90.7%、36.0% 和 40.3% 均为表 IX 的在线对照，批处理结果单列。未重新执行定位实验，未独立验证理论、外部文献或预测性能。

图 1 写 44.7 μs，正文和表 VIII、XI 写平均 35.4 μs。保留原图并沿用正文与表格口径。缺少计时原始记录，差异成因未确定。校对根据文字提出删除空间提示，主会话核对图中确有顶部通路和虚线后保留。全文词法工具仍有 766 个旧式文风规则命中，原稿为 786 个。跨文件对比覆盖 31 个输入文件，产生 19 条提示，包含引言选材、结论中的数据取舍和既有措辞。此处交付工作稿，未做全文风格清理或投稿验收。

## 匿名选段比较

两位模型读者以相反顺序阅读原稿与最终稿的摘要、引言首段、架构开头和环境切换动机。领域读者 Hydrogen medium 用时 14.7 秒，跨领域读者 Carbon medium 用时 54.8 秒。两位都选最终稿，原稿、并列和均不选各 0 票。两人都复述了同一面玻璃幕墙如何给 LiDAR 提供几何结构并让 GNSS 信号发生反射。领域读者希望直接点明桥面速度反馈进入 Tier 1。跨领域读者可能混淆在线全球定位和事后对齐真值的评分操作。按比较约定不依据投票再选稿。

共核对 14 个独立有效会话，运行记录中没有失败回执。开发试验只支持本例的模型偏好，改进还包含主会话的选材和写作贡献。下一步优先测试让主笔自行控制证据密度、保留更多原文，以及减少跨章节重复上下文的成本。

## 复现

从本机保存的原稿、私有输入与回执离线复核。验证器需要 PyMuPDF 1.25.5，原稿和合稿的编译需要 IEEEtran 和 latexmk。新运行的材料与指令应使用单独目录。

~~~sh
cd /home/dev/ws_iap/deps/academic-writer
G=/home/dev/ws_iap/paper/GLIO3
O=/home/dev/ws_iap/results/academic_writer_glio3_v073
S="$PWD/skills/academic-writer/scripts"
data-run -- python3 -m unittest discover -s tests
data-run -- python3 tools/validate_package.py
data-run -- python3 "$S/illustrate.py" inspect "$O/visual" --brief "$O/visual/brief.txt" --image "$O/visual/system.png" --image "$O/visual/vertical.png" --image "$O/visual/original-page.png"
data-run -- python3 "$S/revise.py" "$O/original" "$O/scope.json" "$O/run" --replay --visual-note "$O/visual/note.txt" --edits "$O/copy.json"
data-run -- python3 tools/read_glio3.py "$O" "$O/final"
data-run -- env PYTHONPATH=/home/dev/ws_iap/.runtime/0/aw073/lib python3 tools/verify_glio3.py "$G" "$O" "$O/final"
~~~

以下命令在新目录再生成一份合稿，保留原件。只应编译可信来源。

~~~sh
OUT=$(data-run -- mktemp -d "$O/recheck.XXXXXXXX")
data-run -- python3 "$S/revision_patch.py" "$O/original" "$O/scope.json" "$O/run" "$OUT/edition" --edits "$O/final-edits.json"
(cd "$OUT/edition/manuscript" && data-run -- latexmk -norc -pdf -outdir=build -pdflatex='pdflatex -no-shell-escape %O %S' -halt-on-error -interaction=nonstopmode main.tex)
~~~

结果目录中的 final/manuscript/build/main.pdf、final/comparison.html 和 GLIO3-v0.7.3-LaTeX.zip 对应同一版。技能压缩包独立于论文，SHA-256 为 961fdb956b0705320b2400d72a4ee4e0e35efc1d04f80c7a0c4a1f8fbaaea9d2。未包含论文或模型记录。
