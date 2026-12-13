# Academic Writer 0.7.4 · GLIO3 改稿交付实测

2026-12-13。基线 b17cf06，功能提交 e3f5028，本地分支 dev/v0.7.4-pdf-comments。[验收约定](v0.7.4-trial.md) · [改稿入口](../skills/academic-writer/references/manuscript-revision.md) · [原稿来源和上一轮编辑记录](glio3-v0.7.3-result.md)。

复用上轮 GLIO3 复原稿、协作回执和最终改稿，保留原项目、定稿和历史包。主会话对照前后文字撰写中文编辑理由，没有重新调用写作模型或重做研究实验。改稿工作流默认交付两份稿件。可信 LaTeX 项目由主会话完成编译与批注，纯文本和 Markdown 使用 HTML 对照，纯审阅和明确只需干净版的任务遵循用户范围。

## 核验结果

| 工作 | 状态 | 核验 |
|---|---|---|
| W0 逐词着色 | PASS | 比对上轮发布的全部 44 个源文件和图件。干净版逐字节相同，标蓝版移除本次着色指令和颜色定义后也全部相同。核查了首页双栏显示 |
| W1 原生批注 | PASS | 10 个实际改稿区域共 21 项编辑理由。第 1、2、4、5、8、9、18 页分别有 9、3、1、2、2、1、3 条。图 1 两条批注跟随图注排在第 5 页。原生 Underline 注释共 287 个四边形，覆盖读回的 319/319 个非空蓝色文字片段，各片段中心均落入批注区域。片段数取决于 PDF 字体与行的切分。所有中文理由读回一致，另在内存副本中修改首条并重开核对 |
| W2 交付与回归 | PASS | 两份 PDF 各 20 页，pdftotext -layout 输出均与上轮定稿一致。干净版没有审阅批注。三次编译的最终轮次均无未解析引用、Overfull 或缺字告警。全套 134/134 测试通过，含 9 个新增测试，覆盖重复短语、跨页、移动、插入、删除、中文、无理由、定位缺失等。包检查与 skill-creator 检查均通过 |
| 安装和复现 | PASS | 安装到当前工作区的 73 份文件与发布包一致。另用项目安装版和解压的双份 LaTeX 源码重建，两份 PDF 再次通过相同的独立检查。未变更全局旧版、未推送。下一次会话的自动选择尚未实测 |

Python 3.12.3、latexmk、pdfLaTeX、PyMuPDF 1.25.5、Poppler。发布包第一次完整重放约 5.15 秒，单次本机观察。包 SHA-256 为 16685e04f033459ea09177a590b1d7c515b91d5d743bab85a5f264eeec0a84c5。

## 复现

从仓库根目录运行。OUT 需要全新路径。此处复用本机已有的隔离 PyMuPDF 依赖。其他环境可在虚拟环境安装 PyMuPDF 1.25.5。

~~~bash
W=/home/dev/ws_iap
O="$W/results/academic_writer_glio3_v073"
D="$W/results/academic_writer_glio3_v074"
export PYTHONPATH="$W/.runtime/0/aw073/lib"
OUT=$(mktemp -d "$W/.runtime/0/glio3-replay.XXXXXXXX")
cp "$D/reasons.json" "$OUT/"
data-run -- python3 -B skills/academic-writer/scripts/revision_patch.py \
  "$O/original" "$O/scope.json" "$O/run" "$OUT/edition" \
  --edits "$O/final-edits.json" --reasons "$OUT/reasons.json" --trusted-tex
data-run -- python3 -B tools/verify_glio3_review.py "$O" "$OUT"
data-run -- python3 -B -m unittest discover -s tests
~~~

## 适用范围

同一编辑决定的多处蓝字共享一段原因。移动和纯删除在附近保留词上定位。词级匹配会遇到调序、重复词和自定义宏的歧义，中文按单字比较，仍需编辑核读。脚本验证定位和文本一致性，理由质量由编辑负责。缺失理由或定位失败时保留可用稿件，拒绝发布缺项的审阅 PDF。完成了 PDF 文件读写和页面渲染验证，未逐款测试桌面阅读器或浏览器的交互界面。请使用支持 PDF 批注的阅读器打开批注列表。直接编译 marked 目录仅生成蓝字，重建审阅批注请按源码包说明运行后处理。
