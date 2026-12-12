# 一篇论文怎样用 Academic Writer 写完

工作流只属于当前论文。它独立维护角色、任务、决策、钩子与状态目录，但允许复用 CLI、认证和不绑定其他工作流的执行桥接。使用自然语言即可，协调者负责发现并调用实际指定模型，不要求用户管理六个对话。

## 第一轮，先判断什么值得写

```text
$academic-writer
这是当前主稿、实验目录和目标刊物。先按完整新稿处理，停在方案。
先核对投稿要求，找 10–20 篇同领域的优秀论文，实际阅读正文和原图。
告诉我最值得强调的发现，给出段落骨架、主图构图和能区分不同解释的实验。
缺了哪些材料请分开写。
```

Scholar 核实当届要求，写清哪条是官方政策，哪条来自样本观察。精读记录包括原文版本、章节与图号。能读摘要、能读正文、实际看过图，三种情况分别记录。研究定位还要核对近期最接近的工作。文风成熟的旧论文可以学习写法，无法替代当前的创新性检索。

主编据此选一句让同行记住的话。Architect 安排段落和过渡，Visualist 按读者第一眼应看到什么设计构图，Scientist 确认主张与证据能否对应，Skeptic 给出最强替代解释。必要时先改问题，再改大纲。完整新稿默认先确认方向。若希望直接成稿，请写明“按你选定的方向直接写完”。

## 第二轮，确定方向和关键图

```text
$academic-writer
采用上轮骨架。先做机制图的英文提示词和预览，放回主稿后按单栏尺寸审看。
结果图使用我给的真实数据生成。同步写 Method 和 Results。
等我确认机制图这一版，再重建可编辑 Draw.io。
```

概念图优先真实素材和可核对的物理关系，抽象结构用简洁矢量表达。每个子图默认最多 2–4 个短英文标签，不必用满。实验设置与结果分开。实测曲线、结果热图和统计图只来自真实数据。没有图像工具时交付提示词和构图要求，明确哪些步骤尚未执行。

[示例交接单](../tests/scientific_narrative_cases/observed/v0.5.0/handoff.md)展示如何作废旧版图的确认、写出给插画模型的英文提示词，并用另一条路径重做结果图。[制图细则](../skills/academic-writer/references/VISUAL_DOCTRINE.md)包含预览、标记替代素材和出图核查。

## 第三轮，逐章创作

```text
$academic-writer
先写方法。让 Scholar 从已经读过的论文里选几个从现象过渡到公式的好例子。
写完后请 Architect 先只看正文，逐段还原逻辑，再对照大纲。
把最关键的推导和主图放在一起看，再完成这一节。
```

技术部分由 Scientist 区分最有价值的发现和必要边界。关键构图至少给两种实质不同的方案。审稿人的偏好留在工作记录，缺失的实验进入待研究清单。先修正实际问题，再做一次有针对性的验证。原来的材料没有变化时可以复用。

## 第四轮，科学复核和独立语言审查

```text
$academic-writer
接着改当前稿。数据重新配对了，检查哪些旧结论仍成立。
更新所有受影响的图表、摘要、正文和结论，把最有价值的结果放回读者最先看到的位置。
最后从干净稿通读一遍，删去无关辩解，保留真正改变解释的条件。
```

保留科学母稿。限页、匿名或更换模板时另做投稿稿。投稿前回看真正交付的 PDF，核对图内文字、元数据、引用、排版与匿名补充材料。组织投稿文件和代为提交是两个操作。后者需作者明确授权。

科学内容稳定后，Gemini medium 在新上下文中只读干净稿和可选的作者样文，Gemini high 主编负责取舍与定稿。分号、解释性括号及插入式长破折号逐处处理。交付前复核实际版本的科学含义与成图。项目记录不足时只报告完成的部分。

## 项目记录和调度

使用[项目操作说明](../skills/academic-writer/references/studio.md)中的 `coordinator.py` 读取可执行任务、生成独立简报、运行已授权路由或导入真实宿主回执。源文件扫描、图像版本检查和终稿核查分别由 `prose_lint.py`、`figure_review.py` 和 `quality_gate.py` 完成。只有实际审查过的稿件可以登记。旧版项目可以保留 `STATE.json`，补记语料来源与图像依赖后再启动工作室。

在仓库根目录运行以下命令，或将 `SKILL` 设为安装目录的绝对路径。将 `PAPER` 改为实际论文目录。已有记录只运行 status。

```bash
SKILL="$PWD/skills/academic-writer"
PAPER="/absolute/path/to/paper"
python3 "$SKILL/scripts/paper.py" --root "$PAPER" init
python3 "$SKILL/scripts/paper.py" --root "$PAPER" status
```

每篇论文在自己的 `.academic-writer/` 中记录进度。按[操作说明](../skills/academic-writer/references/notebook.md)填写实际阅读记录、重大决定和材料路径。脚本仅根据登记文件和各环节的依赖标出过期记录，不会自动搜索、阅读、评分或认证论文。

例如，将配对结果表用 `--track` 登记到 plan。表格改变后，status 会提示复查 plan 和依赖它的正文、图、审查与投稿稿。文献原文未变，已有的阅读记录可以保留。每轮只由主编更新记录。没有可写项目目录时，用简洁的交接说明代替这些文件。

## 指定的模型分配与运行前检查

| 角色 | 指定路由 | 职责 |
|---|---|---|
| Editor，兼任 Humanizer | Gemini high，复读 medium | 统一科学主线和作者口吻，选择最有力的准确表达，整合全文 |
| Scholar | Gemini high | 文献、投稿要求、最接近的对照与反例 |
| Architect | Gemini high | 跨章节论证、段落顺序、证据与版面取舍 |
| Visualist | Codex high | 构图、提示词、预览审查和制图交接 |
| Scientist | Codex high，难题可用 xhigh | 数学、代码、数据与推断核查 |
| Skeptic | Codex high，难题可用 xhigh | 只提出能影响判断的异议，同时寻找被低估的发现 |

完整论文及已委派的修订角色必须按表运行，除非作者明确更改。先检查实际宿主、codex/agy 可执行程序、登录状态、模型和推理档位。不能仅凭缺少 API key 判断不可用。AGY 原生子会话只承担实际支持的 Gemini 角色，三位 Codex 专员使用本机已登录 CLI 或经验证的中立桥接。角色不会直接争抢论文文件的编辑权。

**本机 Codex 路由**：在已登录的环境中优先检查并运行。以下示例须替换为实际授权的任务材料和论文路径。doctor 不向模型发请求，不能证明指定模型可用。首次用不敏感内容做真实试运行。

```bash
python3 "$SKILL/scripts/codex_dispatch.py" doctor
python3 "$SKILL/scripts/codex_dispatch.py" run visualist --root "$PAPER" --brief figure.txt --image preview.png --authorized
python3 "$SKILL/scripts/codex_dispatch.py" run scientist --root "$PAPER" --brief evidence.txt --evidence results.csv --authorized
python3 "$SKILL/scripts/codex_dispatch.py" run skeptic --root "$PAPER" --brief review.txt --authorized
```

默认使用已配置可用的 gpt-6.2-sol 模型标识，可用 --model 指定实际支持的 Codex 模型。Scientist 和 Skeptic 的 --deep 使用 xhigh。每个任务独立记录在论文的 .academic-writer/dispatch 下。缺少实际运行结果、路由不符、认证失败或超时时，不自动换为 Gemini。保留其他已完成工作并标明缺失的角色。CLI 仍通过已配置的模型服务处理授权材料；不需要额外 API 密钥不等于离线推理。

允许复用 Forge 的底层 CLI 调度设计或接受任意 Academic Writer brief 的中立桥接，但当前人格绑定的 forge_dispatch 会启动 Maverick 专属任务，不直接用于代替 Academic Writer 角色。仅当桥接可以不继承其他工作流人格、状态、钩子和协作记录时才调用。

**本地预览**仅打印任务。将本轮问题和允许使用的证据写入 UTF-8 文本 `brief.txt`。输出包含输入原文，请妥善保管。

```bash
python3 "$SKILL/scripts/role.py" panel --brief brief.txt
python3 "$SKILL/scripts/role.py" editor --copyedit --brief clean.txt
python3 "$SKILL/scripts/role.py" scientist --deep --brief derivation.txt
```

**选择可选的双模型 API 调用**时，文本适配器需要环境中的 `GEMINI_API_KEY` 与 `OPENAI_API_KEY`。将 `GEMINI_MODEL` 和 `OPENAI_MODEL` 分别设为账户可用且支持相应推理档位的准确 API 模型 ID。不读取 CLI 登录状态。不要把密钥写入论文、提示词或仓库。

下面的命令仅适用于已同意向两个服务发送材料、承担费用并把评阅意见交给 Gemini 主编的情况。它会并发请求五位专员，全部成功后第六次调用主编。任一专员失败时保留已完成的意见，退出码为 2，不自动更换模型。仅单角色时使用 `--model`，无需发给另一个服务。

```bash
python3 "$SKILL/scripts/role.py" panel --brief brief.txt \
  --gemini-model "$GEMINI_MODEL" --openai-model "$OPENAI_MODEL" \
  --adapter "$SKILL/scripts/provider_api.py" --share-reviews

python3 "$SKILL/scripts/role.py" editor --copyedit --brief clean.txt \
  --model "$GEMINI_MODEL" --adapter "$SKILL/scripts/provider_api.py"
```

此 API 脚本仅处理文本；不适用上述原生 CLI 路由的本机证据及图片访问。宿主负责检索、实际看图、调用绘图模型、编辑文件与编译。这里的 API 路由由调用者指定的 OpenAI 模型执行。可以按[接口约定](../skills/academic-writer/references/editorial-team.md)接入已信任的独立程序。输出区分请求参数与服务返回的模型信息和推理档位。接口参考 [OpenAI Responses](https://developers.openai.com/api/reference/resources/responses/methods/create/) 和 [Gemini generateContent](https://ai.google.dev/api/generate-content)。
