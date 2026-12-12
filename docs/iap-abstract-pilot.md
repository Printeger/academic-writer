# IAP 摘要试验合同 · W0–W2

沿用 [v0.7 方案](v0.7-authoring-plan.md) 的三条件设计和停止规则。本次按用户要求把开发样本换为 IAP。只评价英文摘要，不修改论文，不替换已安装技能，不启动跨稿验证。以 v0.6.0 的 2fdddb0 为代码基线。

- 冻结 IAP fba010366ccfd9ffc56d50d10065830272cb897d 下 NC 文稿的五个正文源文件，不读 main.tex 的原摘要。证据地位限于稿件自报。核心问题是选路和故障剔除如何分别影响路线和全局定位。保留仿真、同一岔口、五个匹配种子、独立停车限制，避免把回放写成闭环实飞。其他场景不与主试验合并。两篇原文来自 [Song 等](https://arxiv.org/abs/2310.10943) 和 [Falanga 等](https://arxiv.org/abs/1804.04811) 的摘要，只作写法对照。
- 实验统一采用英文单段、最多 200 个空白分词，属于实验预算。每个区组 A 旧 Editor 和旧章节材料、B 旧 Editor 和精选简报、C 专职作者和与 B 相同的简报。固定一个科学定位，写作均用 Gemini 4 Neon high，轮换 ABC、BCA、CAB。共享同版上游意见，A 保留旧章节写作节点和完整正文。每份独立起草，由干净上下文的 Gemini medium 读者及 Codex high 科学核查提供一次反馈，各自原角色返修一次。不给主编改写权。每条件三次，初稿和交付稿都保存。比较章节写作条件，不推断全文流程。请求失败留记录，允许仅恢复没有有效返回的调用，禁止重抽不喜欢的输出。
- 评测使用与写作隔离的新会话。对每位评阅人独立匿名、均衡展示位置。逐篇首次复述问题、证据、边界和可删句，再按区组比较，允许平局和全部不可接受。独立核查全文事实，重大错误含反向、错数、错误分母、虚构归因或范围扩大。复述须准确恢复选路与定位的区别、直接证据、仿真边界且不误读为到达保障。每人分报，模型不得替代人类。记录每次调用身份、输入输出哈希、时长和可得用量。失败、缺评和超时保留在 9 份分母内。
- 三份 C 交付稿重大错误为零、满足篇幅，作者复述成功至少 2/3 且不低于 B，对 A 和 B 分别至少两次严格胜出才支持下一阶段。平局不算胜，缺评保持 OPEN。只作开发判断。原始结果和盲评密钥保留在本地试验目录，提交代码不打包论文、密钥或范文全文。

## 试验入口

在仓库根目录运行。下列示例使用 Bash，`R` 指向权限受控的试验目录，`IAP` 指向含指定提交的 IAP 仓库。仅复核既有结果时不要重新冻结或发起模型调用。冻结读取本地 `sources/2310.10943.html` 和 `sources/1804.04811.html`，保存为上述 arXiv 页面原始 HTML。原文更新会导致输入哈希不符，须另立试验，禁止静默替换。正式试验哈希为 `9c29b8d2c91302cc5c74071b00e4d7079c03e0c60bceea1a121a7be87bbdecce`。

```bash
data-run -- python3 tools/freeze_iap.py "$IAP" "$R"
data-run -- python3 -m unittest discover -s tests
data-run -- python3 tools/validate_package.py
```

真实派工需要已授权的模型服务及可写的 CLI 运行目录。在本机为数据盘设置会话级 HOME 和 CODEX_HOME，复用现有登录，勿提交凭据。使用同一试验目录顺序执行以下阶段。每条命令只在授权范围内使用。已验证的相同请求直接复用，发生中断仅恢复缺失阶段。禁止在两个进程中同时启动同一项任务。

```bash
run_pilot() {
  data-run -- env HOME="$R/agy-home" CODEX_HOME="$R/codex-home" python3 "$@"
}
run_pilot tools/prepare_abstract.py "$R" --authorized
for stage in draft critic check final
do
  run_pilot tools/write_abstracts.py "$R" "$stage" --authorized || break
done
run_pilot tools/abstract_eval.py "$R" html
run_pilot tools/abstract_eval.py "$R" gemini --authorized
run_pilot tools/abstract_eval.py "$R" codex --authorized
run_pilot tools/abstract_score.py "$R" --audit gemini codex --authorized
```

只把 `blind-review.html` 交给作者。题目首次显示后由作者主动合上，四项复述均需填写，全部完成后再分组排序。页面离线运行，下载的 JSON 不含条件映射。初读封存用于避免无意回看，不防止刻意打开源文件。模型复述是单次阅读输出，无法证明人类记忆过程。评阅者之间、撰写和评阅之间使用新会话，模型家族相同可能引入偏好。选择全部拒绝时该区组三个配对都记 reject。

```bash
run_pilot tools/abstract_eval.py "$R" import --response "$REVIEW_JSON"
run_pilot tools/abstract_score.py "$R" --audit human --authorized
data-run -- python3 tools/abstract_score.py "$R"
data-run -- python3 tools/pilot_metrics.py "$R"
```

导入只写本地。最后一次模型核查会提交作者的复述和原文，另需该材料的授权。成对结果 CA 表示 C 相对 A，CB 和 BA 同理。未提交真人记录时只报告两位模型评阅者的独立结果。事实复核依据原稿，不能证明实验数据本身为真。

## 单独使用摘要作者

按技能内的简报 schema 准备经过核实的材料。每项主张关联至少一个证据和限制，明确主要反证与数值单位。证据事实需人工或独立科学审阅者核查，格式校验只能发现缺字段和断链。下列默认只预览，不发送。已授权执行时指定实际模型并添加 `--authorized`。返修同时传入 `--draft` 和 `--review`。本入口不升级已安装技能，不更改旧项目。

```bash
data-run -- python3 skills/academic-writer/scripts/abstract_writer.py "$R/brief.json"
```

### 本次执行的偏差与恢复

固定稿件和作者模型不变。主编定位由本轮负责人在写作前选定，独立主编指令使用 `--editor` 入口，在冻结后单独试读简报，其意见不回灌本轮。旧版比较复用了其作者指令和章节图定义，本轮未复刻旧版完整论文项目。

Codex 6.2 Sol 出现容量错误及持续 HTTP 429。保留已完成的五份科学检查，第一组 A 及第三组全部改请求 Codex 6.3 Astra high。未获得成功回执的尝试全部留存。两版均使用同一问题、全文和检查职责。所有 Codex 匿名初读、比较与独立核查统一请求 6.3 Astra high。模型选择在 pilot_calls.py 明示，未更改默认安装或用户配置。不能把小样本偏好完全归因于作者人格。

旧超时 300 秒导致一份返修无有效输出，后续恢复等待上限为 600 秒。输出预算和返修次数不变。仅无有效输出的任务允许恢复，重试记录保留在 failures。并行调度只为节约等待时间，离线复核按各阶段重新构造请求，对比内容、会话及回执。
