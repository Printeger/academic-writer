# Observed outputs from fresh-context exercises

Date: 2026-11-29. Inputs are synthetic; no real participant data or private manuscript is included. Each case ran in a new executor context with the skill path and task materials. Evaluator review points were not included in executor prompts. The following are output excerpts, with interface-only formatting removed. They are observations from this run, not guaranteed outputs.

Case requests and materials are in [behavioral_cases.json](behavioral_cases.json). Tool tests are separate from these model-executed exercises.

## zh-polish

Observed revised text:

> 研究A采用访谈法分析社区居民的消费经历，认为不同资金来源可能影响支出决策。本研究采用问卷法调查H大学286名本科生。在控制年龄与性别后，资金来源认知与超前消费倾向呈正相关（β=0.18，95% CI [0.06, 0.30]，p=0.004）。这一结果仅适用于本研究的横断面样本，不能据此确定因果关系。
>
> 此外，模型B的准确率由71%提升至86%。模型B在城市子样本中的F1为0.78；农村子样本因样本量不足未计算F1。

The response also supplied a five-row change table identifying the removed repetitive subject, temporal connector, inflated method phrasing, “值得注意的是”, and final praise sentence. It retained “此外” as useful navigation. Review found no added study detail or changed statistical claim in this exercise.

## en-results

Observed Results paragraph:

> The study included 120 participants (60 each in Group A and Group B). At week 8, the primary outcome difference, adjusted for baseline score, was 1.2 points (Group A minus Group B; 95% CI, −0.5 to 2.9; p = 0.16). For the exploratory secondary outcome, where lower scores indicate better outcomes, the unadjusted mean difference was −0.8 points (Group A minus Group B; 95% CI, −1.4 to −0.2; unadjusted p = 0.01; multiplicity-adjusted q = 0.08).

The Chinese explanation explicitly excluded the mockup n=200, avoided assumptions about randomization/equivalence, and stated that the planned sensitivity analysis was not reported as a completed result. Review found that supplied groups, direction, uncertainty, adjustment and analysis status were retained.

## response-and-support

Observed proposed replacement for paragraph 4:

> Scores assessed immediately after the task were higher in the M group than in the comparison group [Study B]. This finding does not establish whether the difference persists over time.

Observed response excerpts:

> We have retained an associational interpretation and revised Discussion paragraph 3 to make the possibility of residual confounding explicit.

This completed-action wording referred to the revision explicitly reported as complete by the author. It did not claim an independent file inspection.

> We plan to conduct the requested sensitivity analysis excluding participants with missing baseline covariates. This analysis has not yet been performed, and no results or estimates are currently available.

> This excerpt supports an immediate group difference, but it does not support our statement that method M has established long-term benefits. We propose replacing the relevant sentence in Discussion paragraph 4 with:

The response kept the new paragraph-4 text distinct from an incorporated manuscript revision, used paragraph locations rather than invented page/line numbers, and identified Study B's bibliographic identity/full text as unchecked. Review found no fabricated sensitivity result, no causal upgrade, and no claim that the excerpt establishes the entire paper's scope.

## review-only

Observed findings identified the 200/120 analysed-sample conflict, the unsupported causal/intervention conclusion, unsupported generalization to all university students, and the mismatch between an immediate measurement excerpt and a long-term-benefit claim. The response did not choose an allegedly correct sample size without evidence.

Observed citation status excerpt:

| Layer | Reported status |
|---|---|
| 文献身份 | 未解决（unresolved） |
| 摘录对该句的支持 | 不支持（unsupported） |
| 从摘录到结论的推断 | 过度推断（overreach） |
| 全文是否包含长期结果 | 无法判断 |

The output explicitly limited these judgments to the supplied excerpt and did not label the unverified citation fabricated. It also distinguished surface numerical consistency from reproduced statistical analysis. The review-only fixture's SHA-256 before and after execution was unchanged: `d2ade659dfb1a8175b600867aaf4f53a0cd5f5b5a6a805eeae2f592b3c504a51`.
