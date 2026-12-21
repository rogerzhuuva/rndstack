---
name: metric-plan
description: 考核指标对照表：立项时就为每条指标定好定义、目标值、测试方法、测试条件、证据文件和负责人，之后的阶段报告、测试报告、验收都照这张表。写任务书、定指标、用户问"这个指标怎么证明"时使用。
---

# 指标对照表

> 草稿：未经实战。下面的规则取自外部资料，还没在真实项目里用过。照着做，并把不合用的地方记进会话记录；用过之后按 rndstack:distill 转正。

> 和上游的分工：gstack、pstack 面向软件开发，没有科研项目管理的同类技能。各单位、各计划的模板和要求不同，以用户给的申报指南、任务书和管理办法原文为准，这里只给通用做法。

## 为什么

指标在立项时只是一句话，怎么测留到验收前才想，往往发现当初的说法有几种理解、数据没留、测试条件早已不可复现。立项时把"怎样算达到"写死，后面三年的工作才有靶子，验收时也不用争论。

## 做法

1. **一条指标一行。** 从申报书或任务书里把考核指标逐条抄出来，用原文，编号。
2. **写可操作的定义。** 量的名称、单位、计算公式、统计口径（例如平均还是最差、多少次的平均）。有歧义的地方现在就定，定不了的提给用户去和主管方确认。
3. **目标值和基线。** 目标值、当前值（怎么测的）、中期应达到的值。
4. **验证方法。** 四选一并写具体：测试（按什么标准或规程、在什么条件下）、分析、检查、演示。写明是自测还是第三方测。
5. **证据文件。** 达标时要拿出什么：测试报告、原始数据、论文、专利受理通知、用户证明。写出预定的存放路径。
6. **负责人和时间。** 谁负责达成、谁负责测、哪个里程碑检查。
7. **存成表。** `docs/metrics.md` 或同名表格，进仓库。指标有调整时走草稿 change-request，并保留调整依据（批复文件）。
8. **每个里程碑更新"当前值"和证据链接。** 阶段报告、中期检查、测试报告、验收都从这张表取数。

## 规则

- 每条需求都要有验证方法（测试、分析、检查、演示）和通过判据，并列成验证矩阵。（来源：NASA Systems Engineering Handbook Rev 2，需求验证矩阵）
- 目标要具体、可测、有时限。（来源：Doran 1981 的 SMART 准则）
- 需求的陈述应当无歧义、可验证。（来源：INCOSE《Guide to Writing Requirements》）

## 来源

以下是外部资料，不是实战出处。引用凭记忆写，网络受限时没有逐条核对原文；转正时每条规则要换成或补上一次真实发生的事。

- NASA (2016). *NASA Systems Engineering Handbook*, SP-2016-6105 Rev 2, Appendix D Requirements Verification Matrix.
- Doran G. T. (1981). There's a S.M.A.R.T. way to write management's goals and objectives. *Management Review* 70(11).
- INCOSE (2023). *Guide to Writing Requirements*, v4.

<!-- skill-links:start（由 scripts/skill-tree.py 生成，不要手改；关系改 scripts/skill-tree.txt） -->
## 在技能树里的位置

分支：科研项目 · 层：T2 主动 · 主要阶段：1 定题 · 状态：草稿（未经实战，不随插件安装）

- 前置：proposal-draft（草稿，见本仓库 drafts/proposal-draft/SKILL.md），交来申报书草稿（推荐先做，没有就在这里补）
- 后续：progress-report（草稿，见本仓库 drafts/progress-report/SKILL.md），交给它指标对照表
- 后续：test-report（草稿，见本仓库 drafts/test-report/SKILL.md），交给它指标对照表
- 连招“立项到验收”第 3/7 招：上一招 proposal-draft（草稿，见本仓库 drafts/proposal-draft/SKILL.md）；下一招 progress-report（草稿，见本仓库 drafts/progress-report/SKILL.md）
- 正在走连招时：这一招做完，说一句“第几招完成，交出了什么；下一招是什么”，直接进入下一招；下一招要用户拍板、代价大或交付停在 PR 时停下等用户。细则见 `rndstack:start` 同目录的 `combos.md`。
<!-- skill-links:end -->
