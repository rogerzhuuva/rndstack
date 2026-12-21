---
name: report-writing
description: RnD：研究报告的写法：结论先行并分级，每个结论指回证据，限定语和把握程度对得上，写明没做什么。用户说"写个报告""把结果整理一下"，或研究做完要成文时使用。
---

# 写研究报告

> 未经实战：下面的规则取自外部资料，还没在真实项目里用过。照着做，把不合用的地方记进会话记录；用过之后按 rndstack:distill 把出处换成实战里发生的事，用不上的规则删掉，再去掉这一行。

> 和上游的分工：pstack `technical-writing` 管句子和文档结构，`principle-explain-the-number` 要求每个数字讲清来历，rndstack:figure-from-script 让数字和图由脚本生成。这个技能只管研究报告特有的：结论怎样分级、措辞的把握程度怎样和证据对齐。之后改写成论文用 rndstack:report-to-paper。

## 为什么

研究报告最常见的毛病是结论比证据走得远：一次实验写成"证明了"，相关写成因果，局部结果写成普遍结论。读的人据此做决定，错了要返工的是他们。

## 做法

1. **先写结论清单。** 三到七条，每条一句完整的话。写不出来就还没到写报告的时候。
2. **每条结论分级。** 已证实（多次独立实验或程序核验）、有支持（一次实验、方向一致）、推测（有理由但没验证）。级别写在结论旁边。
3. **每条结论指回证据。** 哪张表、哪张图、哪次运行（实验记录的编号）。指不回去的降级或删掉。
4. **措辞跟着级别走。** 已证实用"是"；有支持用"实验显示""在某条件下"；推测用"可能""我们猜测"。全篇同一级别用同一组词。
5. **写清适用范围。** 数据范围、条件、样本量；哪些情况没测过。
6. **写没做的和没成的。** 负结果、放弃的路线、已知问题各有一节。
7. **结构。** 摘要（结论和级别）、问题与判定规则、方法、结果、讨论（局限）、下一步。读的人只读摘要也不会被误导。
8. **交审。** 用 rndstack:research-doc-review 逐条核对结论和证据。

## 规则

- 用一套校准过的词表达把握程度，并与证据的数量、质量、一致性挂钩。（来源：IPCC 第五次评估报告不确定性处理指导说明，Mastrandrea 等 2010）
- 证据的确定性分级，并明确说明降级的原因。（来源：GRADE 工作组，Guyatt 等 2008）
- 结论先行，下面逐层给出支撑。（来源：Minto《金字塔原理》）

## 来源

以下是外部资料，不是实战出处。引用凭记忆写，网络受限时没有逐条核对原文；有了实战经验后，每条规则要换成或补上一次真实发生的事。

- Mastrandrea M. D. et al. (2010). *Guidance Note for Lead Authors of the IPCC Fifth Assessment Report on Consistent Treatment of Uncertainties*. IPCC.
- Guyatt G. H. et al. (2008). GRADE: an emerging consensus on rating quality of evidence and strength of recommendations. *BMJ* 336(7650). https://doi.org/10.1136/bmj.39489.470347.AD
- Minto B. (2009). *The Pyramid Principle: Logic in Writing and Thinking*, 3rd ed. Pearson.

<!-- skill-links:start（由 scripts/skill-tree.py 生成，不要手改；关系改 scripts/skill-tree.txt） -->
## 在技能树里的位置

分支：写作与发表 · 层：T2 主动 · 主要阶段：7 交付

- 前置：`rndstack:experiment-log`，交来实验记录（推荐先做，没有就在这里补）
- 后续：`rndstack:slides-from-report`，交给它研究报告
- 连招“报告到投稿”第 2/9 招：上一招 `rndstack:literature-scan`；下一招 `rndstack:figure-from-script`
- 连招“报告到汇报”第 1/4 招：起手；下一招 `rndstack:figure-from-script`
- 正在走连招时：这一招做完，说一句“第几招完成，交出了什么；下一招是什么”，直接进入下一招；下一招要用户拍板、代价大或交付停在 PR 时停下等用户。细则见 `rndstack:start` 同目录的 `combos.md`。
<!-- skill-links:end -->
