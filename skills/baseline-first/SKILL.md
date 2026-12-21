---
name: baseline-first
description: RnD：做任何改进之前，先立一个最简单的基线和对照，用同样的数据、指标、调参预算跑出来，之后的每个改进都和它比。用户说"新方法比原来好多少""先搭个复杂模型"，或实验没有对照组时使用。
---

# 先立基线

> 未经实战：下面的规则取自外部资料，还没在真实项目里用过。照着做，把不合用的地方记进会话记录；用过之后按 rndstack:distill 把出处换成实战里发生的事，用不上的规则删掉，再去掉这一行。

> 和上游的分工：gstack `/eval-plan` 定评测计划，pstack 的 benchmark-checklist 管性能测量的做法。这个技能只管一件事：对照组是什么、是否被公平对待。

## 为什么

没有基线，"提升了 5%"没有意义；基线没认真调，提升多半来自调参而不是方法。文献里反复出现的情况是：把简单基线调好以后，许多号称的改进消失了。

## 做法

1. **选基线。** 至少两个：一个傻瓜基线（多数类、均值、随机、规则），一个当前做法或公认的简单方法。
2. **同样的条件。** 同一份数据划分、同一个指标、同样的预处理、同样的调参预算（搜索次数、算力）。条件写进实验记录（`rndstack:experiment-log`）。
3. **先跑基线并存结果。** 在跑新方法之前，把基线的数、配置、种子存下。之后不再回头改基线，除非发现它有错，改了就全部重比。
4. **多个种子。** 基线和新方法都跑多次，报均值和波动；差距小于波动的不算改进。
5. **一次加一样。** 新方法有几处改动的，逐个加上去看各自贡献（消融），而不是只比首尾。
6. **如实报告。** 基线赢了或打平，照写；这是`rndstack:negative-result` 的素材。

## 规则

- 改进要和调好的强基线比，并用消融说明增益来自哪里。（来源：Lipton & Steinhardt 2018 "Troubling Trends in Machine Learning Scholarship"）
- 给基线同样的调参预算后，许多架构上的"进步"不复存在。（来源：Melis 等 2018）
- 调好的简单方法常常胜过新发表的复杂方法，且许多结果难以复现。（来源：Ferrari Dacrema 等 2019）

## 来源

以下是外部资料，不是实战出处。引用凭记忆写，网络受限时没有逐条核对原文；有了实战经验后，每条规则要换成或补上一次真实发生的事。

- Lipton Z. C., Steinhardt J. (2018). Troubling Trends in Machine Learning Scholarship. https://arxiv.org/abs/1807.03341
- Melis G., Dyer C., Blunsom P. (2018). On the State of the Art of Evaluation in Neural Language Models. *ICLR 2018*. https://arxiv.org/abs/1707.05589
- Ferrari Dacrema M., Cremonesi P., Jannach D. (2019). Are We Really Making Much Progress? A Worrying Analysis of Recent Neural Recommendation Approaches. *RecSys 2019*. https://doi.org/10.1145/3298689.3347058

<!-- skill-links:start（由 scripts/skill-tree.py 生成，不要手改；关系改 scripts/skill-tree.txt） -->
## 在技能树里的位置

分支：研究方法 · 层：T2 主动 · 主要阶段：3 评审

- 前置：`rndstack:research-question`，交来可检验的研究问题（推荐先做，没有就在这里补）
- 连招“用实验回答质疑”第 2/6 招：上一招 `rndstack:doubt-to-experiment`；下一招 `rndstack:experiment-log`
- 连招“一轮实验到可复现”第 2/7 招：上一招 `rndstack:data-provenance`；下一招 `rndstack:experiment-log`
- 正在走连招时：这一招做完，说一句“第几招完成，交出了什么；下一招是什么”，直接进入下一招；下一招要用户拍板、代价大或交付停在 PR 时停下等用户。细则见 `rndstack:start` 同目录的 `combos.md`。
<!-- skill-links:end -->
