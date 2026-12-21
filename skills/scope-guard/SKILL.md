---
name: scope-guard
description: RnD：实现中发现要做的比定稿多时，停下来把多出的部分记账，不顺手做掉，留给关口由用户定。用户说"顺便把这个也做了""范围越来越大"，或实现中发现定稿没写到的活时使用。
---

# 守住范围

> 未经实战：下面的规则取自外部资料，还没在真实项目里用过。照着做，把不合用的地方记进会话记录；用过之后按 rndstack:distill 把出处换成实战里发生的事，用不上的规则删掉，再去掉这一行。

> 和上游的分工：gstack `/freeze` 把编辑锁在一个目录里，管的是"改哪些文件"；pstack 的 principle-subtract-before-you-add 讲先删后加。这个技能只管实现阶段发现的新活怎样记账、交回关口。

## 为什么

范围不是一次性变大的，是一处处"顺手"加出来的。每一处都看似很小，合起来就是没评审过的设计、没估过的工期，交付时还说不清哪些改动是定稿要求的。

## 做法

1. **对照定稿。** 动手改一处之前，先问：定稿里有这一条吗？有就做；没有就是范围外。
2. **记账，不动手。** 范围外的写进会话记录的"范围外"一节：发现了什么、为什么像是要做、估计多大、不做会怎样。
3. **分三类。** 不做定稿就跑不通的（阻塞），记下并立即告诉用户；能单独成一项的（新需求），留给下一轮；纯属想改得更好的（打磨），默认不做。
4. **到关口一次交。** 阶段结束时把清单交给 `rndstack:decision-gate`，由用户逐条定：并入本轮、下一轮、不做。
5. **并入本轮的回到定稿。** 用户批准并入的，先改定稿（`rndstack:consolidate-spec`）再实现，不让代码领先于文档。

## 规则

- 范围变化要经过变更控制，不在实现里悄悄吸收。（来源：PMI《PMBOK 指南》第 6 版 5.6 节"控制范围"）
- 先定投入上限，超出时砍范围而不是延期。（来源：Singer 2019《Shape Up》的 appetite 与 scope hammering）
- 记下的范围外事项要有处置结论，不能只挂着。（来源：同上，"nice-to-have" 默认不做）

## 来源

以下是外部资料，不是实战出处。引用凭记忆写，网络受限时没有逐条核对原文；有了实战经验后，每条规则要换成或补上一次真实发生的事。

- Project Management Institute (2017). *A Guide to the Project Management Body of Knowledge (PMBOK Guide)*, 6th ed., §5.6 Control Scope.
- Singer R. (2019). *Shape Up: Stop Running in Circles and Ship Work that Matters*. Basecamp. https://basecamp.com/shapeup

<!-- skill-links:start（由 scripts/skill-tree.py 生成，不要手改；关系改 scripts/skill-tree.txt） -->
## 在技能树里的位置

分支：主线·流程 · 层：T1 被动 · 主要阶段：5 实现

- 协同：`rndstack:change-request`，实现中记下的范围外事项，批准并入时按变更评估
- 连招“想法到 PR”第 10/16 招：上一招 pstack `poteto-mode`；下一招 `rndstack:delegate-verify`
- 正在走连招时：这一招做完，说一句“第几招完成，交出了什么；下一招是什么”，直接进入下一招；下一招要用户拍板、代价大或交付停在 PR 时停下等用户。细则见 `rndstack:start` 同目录的 `combos.md`。
<!-- skill-links:end -->
