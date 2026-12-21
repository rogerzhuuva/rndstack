---
name: milestone-review
description: 中期检查、里程碑评审之前的自查：逐条对照任务书的指标和进度，核对证据是否齐全，提前列出缺口、风险和补救计划。用户说"准备中期检查""里程碑要到了"时使用。
---

# 中期检查

> 草稿：未经实战。下面的规则取自外部资料，还没在真实项目里用过。照着做，并把不合用的地方记进会话记录；用过之后按 rndstack:distill 转正。

> 和上游的分工：gstack、pstack 面向软件开发，没有科研项目管理的同类技能。各单位、各计划的模板和要求不同，以用户给的申报指南、任务书和管理办法原文为准，这里只给通用做法。

## 为什么

中期检查的价值在于还来得及补救。只把它当成一次汇报来应付，缺口就会留到验收；而到验收才暴露的缺口，往往已经没有时间和经费去补。

## 做法

1. **取齐依据。** 任务书、指标对照表（草稿 metric-plan）、最近的阶段报告（草稿 progress-report）、检查通知里的要求。
2. **逐条对指标。** 每条写：中期应达到的值、当前值、证据文件。分三种：达到且有证据、达到但证据不全、未达到。
3. **逐项对进度和交付物。** 任务书里到中期应完成的任务和交付物，逐项核对是否存在、在哪。
4. **核证据本身。** 打开每份证据看一眼：版本对不对、数字和报告一致不一致、测试条件是否符合指标定义、成果是否标注了项目。
5. **列缺口。** 每个缺口：差多少、原因、补救措施、需要的时间和资源、是否需要申请调整。按对验收的威胁排序。
6. **重估风险。** 更新草稿 risk-register：照现在的速度，哪些终期指标有危险。
7. **内部预审。** 正式检查前，请没参与的人照检查要求过一遍（rndstack:research-doc-review，或草稿 review-panel 按"指标、经费、成果、管理"几个角度审）。
8. **交用户定。** 需要申请调整指标、延期、调整预算的，通过 rndstack:decision-gate 让用户决定，不自行在材料里淡化。
9. **写汇报材料。** 先讲完成度和证据，再讲缺口和补救，最后讲下阶段。幻灯做法见草稿 slides-from-report。

## 规则

- 里程碑评审有事先规定的进入条件和通过判据，按判据和证据判断是否可以进入下一阶段。（来源：NASA NPR 7123.1 附录中各类技术评审的 entrance / success criteria）
- 技术评审的目的是尽早暴露问题，评审发现的行动项要有负责人并跟踪到关闭。（来源：NASA Systems Engineering Handbook Rev 2 第 6.7 节）

## 来源

以下是外部资料，不是实战出处。引用凭记忆写，网络受限时没有逐条核对原文；转正时每条规则要换成或补上一次真实发生的事。

- NASA. NPR 7123.1D, *NASA Systems Engineering Processes and Requirements*, Appendix G.
- NASA (2016). *NASA Systems Engineering Handbook*, SP-2016-6105 Rev 2, §6.7 Technical Assessment.

<!-- skill-links:start（由 scripts/skill-tree.py 生成，不要手改；关系改 scripts/skill-tree.txt） -->
## 在技能树里的位置

分支：科研项目 · 层：T3 进阶 · 主要阶段：6 检查 · 状态：草稿（未经实战，不随插件安装）

- 前置：progress-report（草稿，见本仓库 drafts/progress-report/SKILL.md），交来阶段报告（必须先有）
- 连招“立项到验收”第 5/7 招：上一招 progress-report（草稿，见本仓库 drafts/progress-report/SKILL.md）；下一招 test-report（草稿，见本仓库 drafts/test-report/SKILL.md）
- 正在走连招时：这一招做完，说一句“第几招完成，交出了什么；下一招是什么”，直接进入下一招；下一招要用户拍板、代价大或交付停在 PR 时停下等用户。细则见 `rndstack:start` 同目录的 `combos.md`。
<!-- skill-links:end -->
