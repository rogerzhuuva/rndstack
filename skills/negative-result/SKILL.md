---
name: negative-result
description: RnD：负结果收尾。实验没得到预期结果、或打算放弃一个方向时，按事先写好的停止规则收手，并把负结果如实写下来。用户说"这个方向不行了""结果是负的怎么写"时使用。
---

# 负结果收尾

> 未经实战：下面的规则取自外部资料，还没在真实项目里用过。照着做，把不合用的地方记进会话记录；用过之后按 rndstack:distill 把出处换成实战里发生的事，用不上的规则删掉，再去掉这一行。

> 和上游的分工：gstack 的 /eval-plan 要求事先写好停止规则。这个技能只管停下之后：负结果怎样如实写出来、留在哪里。

## 为什么

负结果不写下来，就会有人再做一遍；只发表正结果，文献整体就会偏。另一种风险是不肯收手：一直换分析方法直到出现显著结果。两者都靠事先写好的规则来防。

## 做法

1. **开始前写停止规则。** 在实验计划里写明：什么结果算支持假设、什么算否定、最多试几次或花多少资源就停。
2. **到点就按规则判。** 结果出来后对照规则下结论，不临时改标准。确实需要改的，写明改了什么、为什么，并把结论降为探索性。
3. **写负结果记录**：原假设、做了什么、得到什么（带区间）、可能的原因、排除了哪些解释、没排除哪些。
4. **区分"没效果"和"没测出来"。** 功效不足时写"未能检测到"，不写"证明无效"。
5. **归档。** 记录、代码和数据和正结果一样保存，放进项目的结论清单。

## 规则

- 假设、主要指标和分析方法在看到结果之前写定并留档；之后的改动标为探索性分析。（来源：Nosek 等 2018）
- 未发表的负结果会让已发表结果整体偏向显著，负结果要和正结果一样留档。（来源：Rosenthal 1979）
- 区间宽到包含有意义的效应时，写"不确定"，不写"无效"。（来源：ASA 声明）

## 来源

以下是外部资料，不是实战出处。有了实战经验后，每条规则要换成或补上一次真实发生的事。

- Nosek B. A., Ebersole C. R., DeHaven A. C., Mellor D. T. (2018). The Preregistration Revolution. *PNAS* 115(11). https://doi.org/10.1073/pnas.1708274114
- Rosenthal R. (1979). The File Drawer Problem and Tolerance for Null Results. *Psychological Bulletin* 86(3). https://doi.org/10.1037/0033-2909.86.3.638
- Wasserstein R. L., Lazar N. A. (2016). The ASA Statement on p-Values. *The American Statistician* 70(2). https://doi.org/10.1080/00031305.2016.1154108

<!-- skill-links:start（由 scripts/skill-tree.py 生成，不要手改；关系改 scripts/skill-tree.txt） -->
## 在技能树里的位置

分支：研究方法 · 层：T3 进阶 · 主要阶段：8 沉淀

- 前置：`rndstack:experiment-log`，交来实验记录（必须先有）
- 连招“一轮实验到可复现”第 6/7 招：上一招 `rndstack:stats-check`；下一招 `rndstack:repro-package`
- 正在走连招时：这一招做完，说一句“第几招完成，交出了什么；下一招是什么”，直接进入下一招；下一招要用户拍板、代价大或交付停在 PR 时停下等用户。细则见 `rndstack:start` 同目录的 `combos.md`。
<!-- skill-links:end -->
