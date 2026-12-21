---
name: review-triage
description: 几个审查来源（人工、gstack /review、/codex、测试）的发现合并成一张表：去重、分级、定谁修、哪些不修并写明理由。审查意见一大堆、用户问"这些都要改吗"时使用。
---

# 审查发现分级

> 草稿：未经实战。下面的规则取自外部资料，还没在真实项目里用过。照着做，并把不合用的地方记进会话记录；用过之后按 rndstack:distill 转正。

> 和上游的分工：gstack `/review`、`/codex` 和 pstack `interrogate` 负责产出发现；pstack 的 triage-issue-reports 只用于它自己的 Slack 自动化。这份草稿只管拿到多份发现以后怎样合并、分级和分派。

## 为什么

几路审查各说各的，同一个问题换着说法出现三次，严重的和吹毛求疵的混在一起。不合并就逐条改，会把时间花在小事上，还可能漏掉真正阻塞的那条。

## 做法

1. **汇总。** 每条发现一行：来源、位置（文件和行，或文档章节）、原话摘要。
2. **去重。** 指向同一根因的合成一条，保留全部来源；来源越多，越可能是真问题。
3. **分级。** 阻塞（错误、数据损坏、安全、违背定稿）、应改（可维护性、遗漏的测试）、建议（风格、可选优化）。拿不准的往高一级放，并写明不确定在哪。
4. **核实。** 阻塞和应改两级逐条复现或读代码确认，确认不了的标"待核实"，不当成事实。
5. **定去向。** 每条写：谁修（本轮自己、交子代理、下一轮）、或不修及理由。不修的理由要能让提出者接受，例如"与定稿第几条冲突"。
6. **交给交付关口。** 表格存进会话记录；阻塞级全部关掉后才进第 7 阶段。

## 规则

- 评审意见标明严重程度，区分必须改和可选的。（来源：Google Engineering Practices "How to write code review comments"，Nit 等标签）
- 每条意见带标签和是否阻塞，方便合并处理。（来源：Conventional Comments 规范的 label 与 blocking 修饰）
- 审查发现要分类、记录处置结论并跟踪到关闭。（来源：IEEE 1028-2008 软件评审与审计标准，异常的分类与处置）

## 来源

以下是外部资料，不是实战出处。引用凭记忆写，网络受限时没有逐条核对原文；转正时每条规则要换成或补上一次真实发生的事。

- Google. Engineering Practices: How to write code review comments. https://google.github.io/eng-practices/review/reviewer/comments.html
- Conventional Comments. https://conventionalcomments.org/
- IEEE Std 1028-2008. *IEEE Standard for Software Reviews and Audits*.

<!-- skill-links:start（由 scripts/skill-tree.py 生成，不要手改；关系改 scripts/skill-tree.txt） -->
## 在技能树里的位置

分支：主线·流程 · 层：T2 主动 · 主要阶段：6 检查 · 状态：草稿（未经实战，不随插件安装）

- 前置：review-panel（草稿，见本仓库 drafts/review-panel/SKILL.md），交来各角度的评审意见（推荐先做，没有就在这里补）
- 后续：release-gate（草稿，见本仓库 drafts/release-gate/SKILL.md），交给它分级后的审查结论（没有做 review-triage 时，直接用 /review 的结论）
- 连招“想法到 PR”第 10/13 招：上一招 gstack `/review`；下一招 release-gate（草稿，见本仓库 drafts/release-gate/SKILL.md）
- 正在走连招时：这一招做完，说一句“第几招完成，交出了什么；下一招是什么”，直接进入下一招；下一招要用户拍板、代价大或交付停在 PR 时停下等用户。细则见 `rndstack:start` 同目录的 `combos.md`。
<!-- skill-links:end -->
