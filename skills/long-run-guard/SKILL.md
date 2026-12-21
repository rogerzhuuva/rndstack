---
name: long-run-guard
description: RnD：无人值守的长时间运行之前定好四件事：检查点、预算上限、止损条件、回来后看什么。用户说"你自己跑一晚上""全部自动做不用问"，或要启动几小时以上的代理、实验、批处理时使用。
---

# 长时间运行的护栏

> 未经实战：下面的规则取自外部资料，还没在真实项目里用过。照着做，把不合用的地方记进会话记录；用过之后按 rndstack:distill 把出处换成实战里发生的事，用不上的规则删掉，再去掉这一行。

> 和上游的分工：gstack 的 runaway-stopper 在事后找出并停掉失控的线程；rndstack:handoff 管离开前的交接，rndstack:flow 的 long-task.md 讲长任务怎样分段。这个技能管开跑之前：把停下来的条件写死。

## 为什么

没人看着的运行有两种坏结局：一是早早卡住空转一夜，二是方向错了却一路跑到底。两者都不是当时能发现的，只能在开跑前把"什么时候停、停下前留下什么"定好。

## 做法

1. **写运行说明。** 目标、完成的判据、不许做的事（不推主分支、不删数据、不对外发送）。存进会话记录。
2. **定检查点。** 每完成一个可验证的单元就提交并推送，在会话记录里写一行进度；这样任何时候中断都能从上一个检查点接着做。
3. **定预算上限。** 时间、轮数、费用各给一个上限（估法见`rndstack:cost-estimate`），工具支持的用参数写死（如限制最大轮数），不支持的写进说明并在每个检查点自查。
4. **定止损条件。** 同一个错误连续出现三次、两个检查点之间没有进展、测试通过数下降、要做说明里不许做的事：遇到任一条就停，写下现场。
5. **遇到要用户定的事不硬闯。** 记成带默认值的假设（rndstack:assumption-ledger）继续做别的；不可逆的一律等用户。
6. **留回来看的东西。** 结束或停下时写：做到哪、证据在哪、停下的原因、下一步建议。用 rndstack:progress-card 或会话记录。

## 规则

- 代理循环要有停止条件，例如最大迭代次数，并在检查点暂停等人反馈。（来源：Anthropic 2024 "Building effective agents"）
- 对会失败的调用设超时和熔断：连续失败就断开，不无限重试。（来源：Nygard 2018《Release It!》第 2 版 Timeouts、Circuit Breaker）
- 长任务把状态存到外部文件和 git，换一个上下文也能接着做。（来源：Anthropic 文档关于长时间任务与多上下文窗口工作的建议）

## 来源

以下是外部资料，不是实战出处。引用凭记忆写，网络受限时没有逐条核对原文；有了实战经验后，每条规则要换成或补上一次真实发生的事。

- Anthropic (2024). Building effective agents. https://www.anthropic.com/engineering/building-effective-agents
- Nygard M. T. (2018). *Release It! Design and Deploy Production-Ready Software*, 2nd ed. Pragmatic Bookshelf.
- Anthropic. Prompting best practices（long-horizon reasoning and state tracking 一节）. https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/claude-4-best-practices

<!-- skill-links:start（由 scripts/skill-tree.py 生成，不要手改；关系改 scripts/skill-tree.txt） -->
## 在技能树里的位置

分支：代理编排 · 层：T2 主动 · 主要阶段：全程

- 前置：`rndstack:cost-estimate`，交来估出的耗量和止损点（推荐先做，没有就在这里补）
- 连招“放手自动做”第 4/10 招：上一招 `rndstack:cost-estimate`；下一招 `rndstack:model-routing`
- 正在走连招时：这一招做完，说一句“第几招完成，交出了什么；下一招是什么”，直接进入下一招；下一招要用户拍板、代价大或交付停在 PR 时停下等用户。细则见 `rndstack:start` 同目录的 `combos.md`。
<!-- skill-links:end -->
