---
name: progress-report
description: 写阶段报告、年度报告、进展汇报：先按指标对照表写完成度和证据，再写偏差和原因，最后写下阶段计划。用户说"写阶段报告""交年度进展""汇报一下进度"时使用。
---

# 阶段报告

> 草稿：未经实战。下面的规则取自外部资料，还没在真实项目里用过。照着做，并把不合用的地方记进会话记录；用过之后按 rndstack:distill 转正。

> 和上游的分工：gstack、pstack 面向软件开发，没有科研项目管理的同类技能。各单位、各计划的模板和要求不同，以用户给的申报指南、任务书和管理办法原文为准，这里只给通用做法。

## 为什么

阶段报告容易写成"做了很多事"的流水账，读的人看不出离指标还有多远。更糟的是把计划写成完成、把局部结果写成达标，到中期检查或验收时对不上。

## 做法

1. **从指标对照表开始。** 取草稿 metric-plan 的表，每条指标写：目标值、本期末的当前值、完成度、证据文件的位置。没有证据的不写"已完成"。
2. **按任务报进展。** 每项任务：计划做什么、实际做了什么、交付物在哪。用"已完成、进行中、未开始、调整"四种状态。
3. **写偏差。** 进度落后、指标有风险、路线调整的逐条写：原因、影响、补救措施、是否需要主管方批准。不藏。
4. **列成果。** 论文、专利、软著、数据集、软件、标准等，只列本项目期内且标注了项目资助的；前期成果不列（对照草稿 prior-work-ledger）。每项给可查的编号或链接。
5. **经费。** 预算、支出、执行率，偏差大的说明原因。数字由财务提供，不估。
6. **下阶段计划。** 写到任务和里程碑，和指标对照表里的中期值、终期值对得上。
7. **数字由脚本生成。** 报告里的数和图按 rndstack:figure-from-script 从结果文件生成；写完按 rndstack:research-doc-review 核对。

## 规则

- 进展报告要分别写：主要目标、完成了什么、取得的成果产出、遇到的问题和变更、下一期计划。（来源：NSF 年度项目报告的固定栏目，Research.gov Project Reporting）
- 技术评审依据事先定好的准则和证据判断进展，而不是依据工作量。（来源：NASA Systems Engineering Handbook Rev 2 第 6.7 节"Technical Assessment"）

## 来源

以下是外部资料，不是实战出处。引用凭记忆写，网络受限时没有逐条核对原文；转正时每条规则要换成或补上一次真实发生的事。

- National Science Foundation. Project Reports（Research.gov 年度与终期报告栏目）. https://www.nsf.gov/awards/report.jsp
- NASA (2016). *NASA Systems Engineering Handbook*, SP-2016-6105 Rev 2, §6.7.

<!-- skill-links:start（由 scripts/skill-tree.py 生成，不要手改；关系改 scripts/skill-tree.txt） -->
## 在技能树里的位置

分支：科研项目 · 层：T2 主动 · 主要阶段：6 检查 · 状态：草稿（未经实战，不随插件安装）

- 前置：metric-plan（草稿，见本仓库 drafts/metric-plan/SKILL.md），交来指标对照表（必须先有）
- 后续：milestone-review（草稿，见本仓库 drafts/milestone-review/SKILL.md），交给它阶段报告
- 连招“立项到验收”第 4/7 招：上一招 metric-plan（草稿，见本仓库 drafts/metric-plan/SKILL.md）；下一招 milestone-review（草稿，见本仓库 drafts/milestone-review/SKILL.md）
- 正在走连招时：这一招做完，说一句“第几招完成，交出了什么；下一招是什么”，直接进入下一招；下一招要用户拍板、代价大或交付停在 PR 时停下等用户。细则见 `rndstack:start` 同目录的 `combos.md`。
<!-- skill-links:end -->
