# 短文交接

## 稿件与核算

沿用绿色文件夹短文的栏目和图号。银色文件夹是另一批样本的会议摘要，未混入本稿。用按永久铸件编号重新匹配的 `tuesday.csv` 替换按托盘位置匹配的旧数。把两种光都命中的铸件分别计入各自总数。按漫射光、掠射光的顺序，浅痕为 14/30、25/30，深痕为 28/30、25/30，合计 42/60、50/60。

标题和正文突出掠射光下浅痕多命中 11 个、深痕少命中 3 个。表 1 保留全部配对结果。删去统计显著性、对比度机制和普遍适用的断言。已核对汇总数，未复跑检测器。本轮只改文字，未收到图件、绘图脚本或版样，尚未看图或验版。

## 图 1　固定机位的布光示意

据制作记录，作者只批准了 `lamp-01.png` 的并排构图。建议退回未经批准的合成俯视图 `lamp-02.png`，两个机位会误导读者。若保留作临时参考，须在图上醒目标注 “Synthetic placeholder — replace”。下月取得授权实拍后，按原并排布局核对机位、取景和灯位。新预览放回正文按刊印尺寸检查，获作者对该版的明确确认后再用 Draw.io 分层重建。若使用照片，须用授权实拍替换合成占位图。

**英文构图提示词（仅图 1）**

> Compose a wide, two-panel schematic on white using the authorised bench photographs as references when available. Repeat the same oblique side view of one plaster cast and one fixed camera in both panels. Align the cast, camera, lens axis and crop exactly. Show diffuse illumination on the left. On the right, place the lamp low beside the cast so the light skims its surface. Keep the lamp position easy to see. Use restrained linework and leave space above each view for labels to be added later. Omit text, numbers, angle values, detection overlays, results and decorative equipment. Avoid photorealism.

## 图 2　只在一种光下命中的铸件数

撤下沿用旧表的 `counts-early.pdf`，上周的校样勾选随之失效。用脚本从 `tuesday.csv` 读取 `diffuse_only_hit` 和 `raking_only_hit`，按浅痕、深痕画两组并列条形，共用从零起的铸件数轴。每组标出总数 30，直接标注漫射光、掠射光及计数，浅痕为 1、12，深痕为 4、1。此图由数据直接绘制，不交插画模型，也不必等图 1 获批。保存脚本与矢量导出件，在原位换图后对照表 1 和图注复核数值及印刷尺寸下的可读性。
