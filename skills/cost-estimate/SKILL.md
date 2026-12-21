---
name: cost-estimate
description: RnD：重操作之前先估时间、调用次数和费用，给出区间而不是一个数，定好止损点再开始。用户问"这要跑多久""会花多少"，或要开大批量代理、长时间运行、批量调用接口时使用。
---

# 先估代价

> 未经实战：下面的规则取自外部资料，还没在真实项目里用过。照着做，把不合用的地方记进会话记录；用过之后按 rndstack:distill 把出处换成实战里发生的事，用不上的规则删掉，再去掉这一行。

> 和上游的分工：rndstack:flow 的"开始之前"只提醒第 3 阶段评审有代价；这个技能把估算推广到所有重操作，并要求定止损点。gstack 的 benchmark-models 比的是模型效果，不估一次任务的花费。

## 为什么

代价大的操作一旦开跑，最贵的是"跑到一半才发现不值"。事前估一次只要几分钟，能让用户在知情时决定做不做、做多大，也给中途停下提供了依据。

## 做法

1. **列出耗量。** 子代理个数 × 每个读写的材料量、外部接口调用次数、实验运行次数 × 单次时长、要人等的时间。
2. **给区间。** 写成"乐观、可能、悲观"三个数，标出最没把握的一项。拿不准时先跑一小份（一个代理、一个样本、一轮），按实测放大。
3. **定止损点。** 写明到哪个数（时间、费用、失败次数）就停下来报告，而不是继续。止损点在开始前写进会话记录。
4. **超过用户的心理价位时先问。** 用户没说过预算的，估算超过平时一次会话的量级就先报给用户。
5. **事后对账。** 结束时把实际耗量和估算并排写一行，偏差大的原因记下，下次估算用。

## 规则

- 估算给范围，并说明不确定性来源；早期估算误差可以是数倍。（来源：McConnell 2006《Software Estimation》第 4 章"不确定性锥"）
- 先定愿意投入多少，再决定做多大。（来源：Singer 2019《Shape Up》的 appetite 与 circuit breaker）
- 用量和费用按工具自带的统计核对，不凭感觉。（来源：Claude Code 文档"Manage costs effectively"，其中的 cost 命令）

## 来源

以下是外部资料，不是实战出处。引用凭记忆写，网络受限时没有逐条核对原文；有了实战经验后，每条规则要换成或补上一次真实发生的事。

- McConnell S. (2006). *Software Estimation: Demystifying the Black Art*. Microsoft Press.
- Singer R. (2019). *Shape Up*. Basecamp. https://basecamp.com/shapeup
- Anthropic. Claude Code 文档：Manage costs effectively. https://docs.anthropic.com/en/docs/claude-code/costs

<!-- skill-links:start（由 scripts/skill-tree.py 生成，不要手改；关系改 scripts/skill-tree.txt） -->
## 在技能树里的位置

分支：主线·流程 · 层：T1 被动 · 主要阶段：全程

- 后续：`rndstack:long-run-guard`，交给它估出的耗量和止损点
- 连招“放手自动做”第 3/10 招：上一招 `rndstack:assumption-ledger`；下一招 `rndstack:long-run-guard`
- 正在走连招时：这一招做完，说一句“第几招完成，交出了什么；下一招是什么”，直接进入下一招；下一招要用户拍板、代价大或交付停在 PR 时停下等用户。细则见 `rndstack:start` 同目录的 `combos.md`。
<!-- skill-links:end -->
