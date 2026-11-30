# 真实论文语料：来源与阅读范围

本版纳入 **10 篇真实论文**，其中机器人学 8 篇、神经科学 2 篇。期刊发表年份覆盖 2017–2021。结构化元数据、实际阅读版本、章节与图表定位，以及原创分析记录在 [manifest.json](../skills/academic-writer/corpus/manifest.json)；检索与使用方法见 [corpus/README.md](../skills/academic-writer/corpus/README.md)。

它是一组用于学习论证选择的实例，不是期刊整体风格的统计样本，也不根据发表年代判断是否使用过 AI。各例中的强断言、实验局限和版本差异都需要继续审查。

## 来源清单

| ID | 论文 / 期刊 / 年份 | 出版记录 | 实际阅读来源与版本 |
| --- | --- | --- | --- |
| `vinsmono2018` | VINS-Mono；IEEE T-RO，2018 | [DOI](https://doi.org/10.1109/TRO.2018.2853729) | [arXiv v1 PDF](https://arxiv.org/pdf/1708.03852)，2017 年预印本；不冒称已逐字核对期刊最终版 |
| `orbslam2_2017` | ORB-SLAM2；IEEE T-RO，2017 | [DOI](https://doi.org/10.1109/TRO.2017.2705103) | [arXiv v2 PDF](https://arxiv.org/pdf/1610.06475)，标注已接收的作者稿 |
| `robotcar2017` | 1 year, 1000 km: The Oxford RobotCar dataset；IJRR，2017 | [DOI](https://doi.org/10.1177/0278364916679498) | [作者项目 PDF](https://robotcar-dataset.robots.ox.ac.uk/images/robotcar_ijrr.pdf)，8 页；在线发表为 2016 年，卷期为 2017 年 |
| `egoplanner2021` | EGO-Planner；IEEE RA-L，2021 | [DOI](https://doi.org/10.1109/LRA.2020.3047728) | [作者托管的排版版 PDF](https://zhepeiwang.github.io/pubs/ral_2021_egoplan.pdf)，2021 年卷期；在线发表为 2020 年 |
| `latency2019` | How Fast Is Too Fast?；IEEE RA-L，2019 | [DOI](https://doi.org/10.1109/LRA.2019.2898117) | [作者接收稿 PDF](https://rpg.ifi.uzh.ch/docs/RAL19_Falanga.pdf)，正文 8 页，文件后附补充材料 |
| `agileflight2021` | Learning high-speed flight in the wild；Science Robotics，2021 | [DOI](https://doi.org/10.1126/scirobotics.abg5810) | [作者接收稿 PDF](https://rpg.ifi.uzh.ch/docs/Loquercio21_Science.pdf)，文件内含补充章节 |
| `cpcflight2021` | Time-optimal planning for quadrotor waypoint flight；Science Robotics，2021 | [DOI](https://doi.org/10.1126/scirobotics.abh1221) | [作者接收稿 PDF](https://rpg.ifi.uzh.ch/docs/ScienceRobotics21_Foehn.pdf)；该版本有重复图号，定位同时注明 PDF 页码 |
| `softsim2020` | Dynamic simulation of articulated soft robots；Nature Communications，2020 | [DOI](https://doi.org/10.1038/s41467-020-15651-9) | [出版社 HTML 全文](https://www.nature.com/articles/s41467-020-15651-9)与官方 Fig. 5、Fig. 6 图片；未读出版社 PDF |
| `brainspace2020` | BrainSpace；Communications Biology，2020 | [DOI](https://doi.org/10.1038/s42003-020-0794-7) | [PMC 全文](https://pmc.ncbi.nlm.nih.gov/articles/PMC7058611/)及机构 PDF，另看官方 Fig. 4 |
| `reinhart2019` | Working memory revived in older adults by synchronizing rhythmic brain circuits；Nature Neuroscience，2019 | [DOI](https://doi.org/10.1038/s41593-019-0371-x) | [PMC 作者稿](https://pmc.ncbi.nlm.nih.gov/articles/PMC6486414/)，另核对出版社元数据与官方 Fig. 2 |

## 阅读与访问说明

阅读日期为 **2026-11-30**。模型通过来源读取与图像查看完成以下核查：每条记录都阅读了实际正文中的研究问题、方法或实验论证、结果解释与局限，每篇至少核看了一张真实图像。七份机器人论文的公开 PDF 临时下载后渲染查看；Nature Communications 例子使用 HTML 正文与出版社图片。两篇神经科学记录也完成了正文与实际图像核看。这些记录未经独立人类领域专家逐项审定。

`access_scope: full_text` 表示已经访问并检查正文，**不表示逐项复现全部实验、审计全部证明、穷尽所有补充材料**。各条 `inspection_note` 写明真实检查范围，`source_locations` 给出章节、图表编号和 PDF 页码或官方图片地址。补充材料、视频和代码未做全面审计。

候选文献遇到无法读取正文时会替换；无法访问的条目没有被包装成已读全文。Nature Communications 例子的 PDF 访问失败不影响已经完成的 HTML 正文与图像阅读。公开全文 URL 将来仍可能变化，应按 DOI 和作者页面重新核验。

## 这组语料如何改变写作行为

- **不把“学术”限定为理论定理。** 系统、数据集和分析工具论文都可以以科学问题和证据组织贡献；它们所需的细节取决于推断任务。
- **不把工程细节一律删除。** 校准、同步、输入信息、测量质量、计时环境和选择规则可能直接决定结论有效性。应移走的是与论证无关的研发过程，保留的是读者判断结果所需的信息。
- **不照搬一种实验统计格式。** 统计单位、重复层次和汇总量应随研究设计确定；已有论文也不能为模糊失败分母或把成功样本统计当成总体表现背书。
- **用图表回答问题。** 本例库包含成对误差比较、机制边界、输入质量干预、模拟与实测对齐、环境覆盖、端点与时间窗等功能。图的数量、版式或漂亮程度不能替代这些论证任务。

上述是本项目的编辑设计原则。使用某篇记录时应回到它的来源位置与 `limits`，不把一个例子推广为某期刊的硬性要求。

## 不随仓库分发全文

仓库保存元数据、链接和短篇原创分析，不保存论文 PDF、原图、长摘录或抓取的全文副本。即使原文允许开放获取，也不以“能下载”替代再分发许可的判断。语料扩展应记录版本、访问范围和具体证据位置；没有相关样本的领域配置必须明确为通用编辑指南。
