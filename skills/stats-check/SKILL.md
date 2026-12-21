---
name: stats-check
description: RnD：统计核对。报告结果里有均值比较、显著性、提升幅度时，在下结论之前核对样本量、区间、多重比较和效应量。用户说"这个提升靠得住吗""做下统计检验"时使用。
---

# 统计核对

> 未经实战：下面的规则取自外部资料，还没在真实项目里用过。照着做，把不合用的地方记进会话记录；用过之后按 rndstack:distill 把出处换成实战里发生的事，用不上的规则删掉，再去掉这一行。

> 和上游的分工：pstack 的 benchmark-checklist 已经管性能测量（限速因素、可重复性、是否真的做了功）。这个技能只管统计推断：样本量、区间、多重比较、效应量；测的是速度或性能时先用 benchmark-checklist。

## 为什么

一次运行比另一次高一点，可能只是种子和抽样的波动。只报一个点估计和一个 p 值，读的人无法判断差别有多大、有多可靠；同时比了很多组再挑显著的报，假阳性几乎是必然的。

## 做法

1. **写下比较什么。** 哪两组、哪个指标、单位是什么、预期方向。这一步在看结果之前写。
2. **数样本和重复。** 每组几个独立样本、几个随机种子。重复少于约 3 次的，只能写成"初步观察"。
3. **报区间，不只报点。** 均值配上置信区间或标准差，写明是哪一种、怎么算的（例如 bootstrap 重采样多少次）。
4. **报效应量。** 差了多少、相对基线是几成，而不只是"显著"。
5. **数比较次数。** 一共做了几次检验；超过一次就做校正（Holm 或 Bonferroni 控制总体错误率，Benjamini-Hochberg 控制错误发现率），并写明用了哪种。
6. **结论分级。** 区间不跨零、校正后仍成立、重复一致的才写"更好"；其余写"差别在波动范围内"。

## 规则

- p 值不等于效应大小，也不等于假设为真的概率；不单凭 p < 0.05 下结论。（来源：ASA 声明）
- 报告里要写明做过的全部比较，不只报显著的那些。（来源：ASA 声明第 4 条原则）
- 实验开始前按预期效应量估算需要的样本量；做不到时在报告里写明功效不足。（来源：Cohen 1988）
- 机器学习的比较里，用多个种子或多份数据切分，配合合适的显著性检验，不用单次运行定胜负。（来源：Dror 等 2018）

## 来源

以下是外部资料，不是实战出处。有了实战经验后，每条规则要换成或补上一次真实发生的事。

- Wasserstein R. L., Lazar N. A. (2016). The ASA Statement on p-Values: Context, Process, and Purpose. *The American Statistician* 70(2). https://doi.org/10.1080/00031305.2016.1154108
- Cohen J. (1988). *Statistical Power Analysis for the Behavioral Sciences*, 2nd ed. Lawrence Erlbaum.
- Holm S. (1979). A Simple Sequentially Rejective Multiple Test Procedure. *Scandinavian Journal of Statistics* 6(2).
- Benjamini Y., Hochberg Y. (1995). Controlling the False Discovery Rate. *JRSS Series B* 57(1). https://doi.org/10.1111/j.2517-6161.1995.tb02031.x
- Dror R. et al. (2018). The Hitchhiker's Guide to Testing Statistical Significance in Natural Language Processing. ACL 2018. https://aclanthology.org/P18-1128/

<!-- skill-links:start（由 scripts/skill-tree.py 生成，不要手改；关系改 scripts/skill-tree.txt） -->
## 在技能树里的位置

分支：研究方法 · 层：T2 主动 · 主要阶段：6 检查

- 前置：`rndstack:experiment-log`，交来实验记录（必须先有）
- 连招“用实验回答质疑”第 4/6 招：上一招 `rndstack:experiment-log`；下一招 `rndstack:verification-gate`
- 连招“一轮实验到可复现”第 5/7 招：上一招 `rndstack:leakage-check`；下一招 `rndstack:negative-result`
- 正在走连招时：这一招做完，说一句“第几招完成，交出了什么；下一招是什么”，直接进入下一招；下一招要用户拍板、代价大或交付停在 PR 时停下等用户。细则见 `rndstack:start` 同目录的 `combos.md`。
<!-- skill-links:end -->
