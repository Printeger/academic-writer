# Academic Writer 0.8.0 · GLIO3 合作者审阅实测

2026-12-13。分支 dev/v0.8.0-review，基线 99b315b，功能提交 13204dd 和 6d44c4a。[验收约定](v0.8.0-trial.md) · [使用方法](../skills/academic-writer/references/coauthor-review.md)。本地当前工作区安装了 78 个文件，逐一核对发布包。全局保留 v0.7.4。未推送，未改动原稿或历史结果。

## 输入和结论

以 v0.7.4 干净稿作待审稿，匹配论文目录中的同名版本，SHA-256 为 9c094184828816ea451625ad26844f0c0ce6fef3884ef7f2d6458839b2e87309。英文正文，中文意见。材料来自此前复原的 GLIO3 稿件，未重跑定位实验。读者先收到选段，图 1 图注选段末尾有截断，后续全文含完整图注。通读材料含姓名，未进行匿名盲评。未向审阅角色提供示例答案。

七种独立视角、五批图像阅读、原生 PDF 批注、离线阅读器、通讯作者归纳、三位章节作者起草、主会话局部改稿、映射意见和复查均实际执行。145/145 自动测试通过，包含 11 个审阅测试。安装包重放独立回执、综合、写作和最终复查成功，重新编译的两份 PDF 排版文字与交付文件一致。测试覆盖一篇真实论文，不能据此推断所有版式的定位精度或作者采纳率。

## 实际阅读

| 角色 | AGY 模型 | 意见数 | 阅读输入 |
|---|---|---:|---|
| R 初读 | Hydrogen medium | 6 | 选段后再次通读 |
| A 结构 | Neon high | 14 | 20 页排版文字 |
| W 文笔 | Neon medium | 9 | 20 页排版文字 |
| L 逻辑 | Hydrogen high | 14 | 20 页排版文字 |
| E 结果 | Neon high | 12 | 20 页排版文字 |
| S 来源 | Neon high | 12 | 20 页排版文字，只核对稿内 |
| V 图表 | Neon high | 62 | 每批 4 页，20 个 PNG 均有读取记录，预览文件摘要逐一相同 |

首轮 12 个独立会话，包含初读选段、六次全文及五批图像。每批视觉任务仅看该批图像，跨页判断需结合其他角色核查。提交整稿不证明模型逐字关注每个段落。全流程 32 个不同的有效会话 ID，含通讯作者 1、章节写作 3、复查 7 + 7 + 2。另有一次不含稿件的连通性测试。综合任务第一次进程中断退出 143，未返回成果，留存中断现场。重新执行后用时 557.5 秒。主会话先依据独立意见确定局部试改范围，在等待综合时并行起草，未将后到的通讯作者建议冒充写作输入。所有决定是试验选择，不代表用户已同意。

## 核验和复查

- W0–W3 通过。129 条原始意见中，90 条建议修改，18 条核对，12 条可选，9 条保留。60 个高亮、54 个区域框、9 个下划线、6 条带引文的页边批注，覆盖 20 页，未定位 0。来源、色值、内容和坐标读回成功。重叠意见独立保留。检查了图表框的页面显示，未对每个框做人工精度评分。HTML 未逐浏览器实测。
- 批注版和输入稿各页 PDF 正文内容流逐字节相同。Poppler 文字和隐藏批注的 72 dpi 渲染均一致。PyMuPDF 只使用 annots=False 时部分页出现像素差异，在内存副本去掉批注对象后 20 页渲染完全一致。未要求带不同批注对象的文件二进制相同。
- W4–W5 通过。15 条采用调整，9 条保留，17 条待核对或讨论，88 条暂缓。首轮复查通过 13/15。主会话统稿在摘要句界误删 3.78 和 0.80，且旺角的 300 秒片段与 2,311 秒序列仍需区分。已恢复数字并区分时段，新增 REFINE 数字丢失检查，表 VII 故意删去的旧转述值单独说明。检查器仅比较数值字面集合，不能识别所有单位、符号、条件或出现次数变化。
- 第二轮复查通过 14/15。结构编辑发现正文与图 10(a) 仍把黄埔全程零反馈等同于全程处于城市模式。正文及图注同步说明其中 1.6% 帧进入隧道模式，两个状态均保持反馈关闭。最终重新调用 A 和 E，另外五个角色的输入逐项相同，复用并验证原始回执。最后 15/15 项由对应角色反馈已解决。该结果限于本次选中的意见。
- W6 通过。8 个文件的 11 处源文范围，20 页干净稿和 20 页逐词蓝字稿，排版文字相同。蓝字 149 个非空文字片段全部有批注覆盖，12 条原因关联 15 个意见编号。最终三次构建末轮未见未解析引用、缺字和 Overfull 提示。
- 尚待处理。图 1、图 8、图 10 等涉及图源和实验口径的其他问题仍需核实。论文中的图 1 标出 44.7 微秒，正文标出 35.4 微秒，试改未擅自替换图内测量值。未经真人审阅，未签署投稿或科学审计结论。

## 离线复现

运行环境为 Python 3.12、PyMuPDF 1.25.5、AGY 1.5.30、latexmk、pdfLaTeX 和 Poppler。以下命令在仓库根目录运行，需本机私有结果。安装包 SHA-256 为 f9212fb0898fc74a855226ec53478fe939a00fa93f00a652b1807d6a1274d345。

~~~bash
W=/home/dev/ws_iap
D="$W/results/academic_writer_glio3_v080"
O="$W/results/academic_writer_glio3_v074"
S=skills/academic-writer/scripts
data-run -- python3 -B -m unittest discover -s tests
data-run -- python3 -B "$S/review_round.py" "$O/edition/clean.pdf" "$D/run" --skim "$D/skim.txt" --replay
data-run -- python3 -B "$S/review_actions.py" chair "$D/run/round.json" "$D/chair" --replay
data-run -- python3 -B "$S/review_actions.py" draft "$D/run/round.json" "$D/writers" "$O/edition/manuscript" "$D/scope.json" "$D/choices.json" --replay
OUT=$(mktemp -d "$W/.runtime/0/aw080-replay.XXXXXXXX")
data-run -- python3 -B "$S/review_markup.py" "$O/edition/clean.pdf" "$D/run/round.json" "$OUT/marked"
data-run -- python3 -B "$S/review_actions.py" edit "$D/run/round.json" "$OUT/revised" "$O/edition/manuscript" "$D/approved-scope.json" "$D/approved-edits.json" "$D/approved-choices.json" --trusted-tex
data-run -- python3 -B "$S/review_actions.py" check "$D/run/round.json" "$D/approved-check" "$D/revised" --pages "$D/approved-pages.json" --replay
data-run -- python3 -B tools/verify_glio3_round.py "$O" "$D"
~~~
