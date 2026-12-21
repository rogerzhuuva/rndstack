---
name: review-panel
description: 评审小组：把一份方案按几个角度分给互不通气的评审者并行审，各存一份意见，再由主持方合并裁决。用户说"多找几个角度审一下""开个评审会"，或方案重要到一个评审不够时使用。
---

# 评审小组

> 草稿：未经实战。下面的规则取自外部资料，还没在真实项目里用过。照着做，并把不合用的地方记进会话记录；用过之后按 rndstack:distill 转正。

> 和上游的分工：gstack `/autoplan` 按固定的四个角色（CEO、设计、工程、开发体验）依次审功能方案。这份草稿用于它不合适的时候：角度要自己定（例如研究方案要统计、数据、可复现几个角度），或要求评审者互相独立、并行。能用 `/autoplan` 的直接用它。

## 为什么

一个评审者只会从自己顺手的角度看，几个人坐在一起又会互相附和。按角度分工、各自独立写、最后才合并，既能看全，又能从"几个人都指出"里看出哪些是真问题。

## 做法

1. **定角度。** 三到五个，每个写一句要回答的问题。例如：需求是否都覆盖、依赖的事实是否成立、失败时会怎样、能否验证、读的人能否照做。
2. **各发一份任务说明。** 同一份材料、各自的角度和问题、输出格式（发现、位置、严重程度、依据）。不让评审者看到彼此的意见。可按 rndstack:delegate-verify 派子代理。
3. **各存一份。** 每份意见原样存到 `docs/designs/reviews/<日期>-<角度>.md`，不改写。
4. **主持方合并。** 去重、分级，做法同草稿 review-triage；评审者互相矛盾的地方单独列出。
5. **裁决。** 主持方能凭证据定的直接定并写理由；涉及取舍的进 rndstack:decision-gate 交用户。
6. **回写。** 接受的修改交 rndstack:consolidate-spec 合进正文。

## 规则

- 评审有明确角色和主持人，发现要记录，评审会上只找问题不讨论解法。（来源：Fagan 1976 的软件审查方法）
- 让每个评审者从一个特定视角读，比让所有人泛泛地读发现的缺陷更多、重叠更少。（来源：Basili 等 1996 的基于视角的阅读）
- 先独立给意见再汇总，避免从众。（来源：Dalkey & Helmer 1963 的德尔菲法）

## 来源

以下是外部资料，不是实战出处。引用凭记忆写，网络受限时没有逐条核对原文；转正时每条规则要换成或补上一次真实发生的事。

- Fagan M. E. (1976). Design and Code Inspections to Reduce Errors in Program Development. *IBM Systems Journal* 15(3).
- Basili V. R. et al. (1996). The Empirical Investigation of Perspective-Based Reading. *Empirical Software Engineering* 1(2).
- Dalkey N., Helmer O. (1963). An Experimental Application of the Delphi Method to the Use of Experts. *Management Science* 9(3).

<!-- skill-links:start（由 scripts/skill-tree.py 生成，不要手改；关系改 scripts/skill-tree.txt） -->
## 在技能树里的位置

分支：代理编排 · 层：T2 主动 · 主要阶段：3 评审 · 状态：草稿（未经实战，不随插件安装）

- 后续：review-triage（草稿，见本仓库 drafts/review-triage/SKILL.md），交给它各角度的评审意见
- 连招“定稿后的新要求”第 2/4 招：上一招 change-request（草稿，见本仓库 drafts/change-request/SKILL.md）；下一招 `rndstack:decision-gate`
- 正在走连招时：这一招做完，说一句“第几招完成，交出了什么；下一招是什么”，直接进入下一招；下一招要用户拍板、代价大或交付停在 PR 时停下等用户。细则见 `rndstack:start` 同目录的 `combos.md`。
<!-- skill-links:end -->
