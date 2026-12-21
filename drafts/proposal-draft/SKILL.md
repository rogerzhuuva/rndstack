---
name: proposal-draft
description: 写申报书、立项书：指标可测，研究内容、技术路线、进度、预算、人员互相对得上，逐条回应申报指南。用户说"写个申报书""准备立项""申请课题"时使用。
---

# 申报书

> 草稿：未经实战。下面的规则取自外部资料，还没在真实项目里用过。照着做，并把不合用的地方记进会话记录；用过之后按 rndstack:distill 转正。

> 和上游的分工：gstack、pstack 面向软件开发，没有科研项目管理的同类技能。各单位、各计划的模板和要求不同，以用户给的申报指南、任务书和管理办法原文为准，这里只给通用做法。

## 为什么

申报书被否通常不是因为想法差，而是评审看不出做成了算什么、指标没法测、内容和预算对不上、没回应指南。立项时写含糊的指标，到验收时就是麻烦：要么够不着，要么说不清够没够着。

## 做法

1. **先读指南原文。** 逐条列出指南的要求（研究内容、考核指标、申报条件、经费范围、格式和篇幅），做成对照表，每条标明申报书在哪一节回应。
2. **定问题和目标。** 用草稿 research-question 的产出：要解决什么、现状和差距、新在哪、成了有什么用。
3. **写考核指标。** 每条指标具体、可测、有目标值和完成时间，并写明怎样测（详见草稿 metric-plan）。不写"显著提升""国际先进"这类没法验收的话。
4. **研究内容拆成任务。** 每项任务写：做什么、交付什么、支撑哪条指标、谁负责。
5. **技术路线。** 说明为什么这条路走得通：前期基础（从草稿 prior-work-ledger 的台账取）、关键难点和备选方案、风险（草稿 risk-register）。
6. **进度和预算跟着任务走。** 每项任务有起止时间和里程碑；每笔预算能对应到某项任务，写出测算依据。
7. **交叉核对。** 做一张表：指标、任务、里程碑、预算、人员互相引用。任何一栏有"孤儿"（没人做的指标、不支撑指标的任务、没有任务的预算）就改。
8. **按评审标准自查并交审。** 用 rndstack:research-doc-review；数字和事实按 rndstack:evidence-first 核对。

## 规则

- 申报书要讲清做什么、为什么值得做、怎样做、怎样判断成没成。（来源：NSF《PAPPG》项目描述的内容要求；Heilmeier 问题清单）
- 目标要具体、可测、有责任人、现实、有时限。（来源：Doran 1981 的 SMART 准则）
- 用逻辑模型把投入、活动、产出、成效连起来，检查每一环是否有依据。（来源：W.K. Kellogg Foundation 2004《Logic Model Development Guide》）

## 来源

以下是外部资料，不是实战出处。引用凭记忆写，网络受限时没有逐条核对原文；转正时每条规则要换成或补上一次真实发生的事。

- National Science Foundation. *PAPPG*, Chapter II.D.2. https://www.nsf.gov/policies/pappg
- DARPA. The Heilmeier Catechism. https://www.darpa.mil/about/heilmeier-catechism
- Doran G. T. (1981). There's a S.M.A.R.T. way to write management's goals and objectives. *Management Review* 70(11).
- W.K. Kellogg Foundation (2004). *Logic Model Development Guide*.

<!-- skill-links:start（由 scripts/skill-tree.py 生成，不要手改；关系改 scripts/skill-tree.txt） -->
## 在技能树里的位置

分支：科研项目 · 层：T2 主动 · 主要阶段：1 定题 · 状态：草稿（未经实战，不随插件安装）

- 前置：research-question（草稿，见本仓库 drafts/research-question/SKILL.md），交来可检验的研究问题和边界（推荐先做，没有就在这里补）
- 前置：prior-work-ledger（草稿，见本仓库 drafts/prior-work-ledger/SKILL.md），交来前期成果台账（推荐先做，没有就在这里补）
- 后续：metric-plan（草稿，见本仓库 drafts/metric-plan/SKILL.md），交给它申报书草稿
- 连招“立项到验收”第 2/7 招：上一招 research-question（草稿，见本仓库 drafts/research-question/SKILL.md）；下一招 metric-plan（草稿，见本仓库 drafts/metric-plan/SKILL.md）
- 正在走连招时：这一招做完，说一句“第几招完成，交出了什么；下一招是什么”，直接进入下一招；下一招要用户拍板、代价大或交付停在 PR 时停下等用户。细则见 `rndstack:start` 同目录的 `combos.md`。
<!-- skill-links:end -->
