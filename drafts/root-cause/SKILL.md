---
name: root-cause
description: 找根因再修。遇到缺陷、测试失败、结果异常时，先稳定复现、缩小范围、二分定位，找到根因再改，并补一个能抓住它的检查。用户说"这个 bug 怎么回事""又坏了"时使用。
---

# 找根因再修

> 草稿：未经实战。下面的规则取自外部资料，还没在真实项目里用过。照着做，并把不合用的地方记进会话记录；用过之后按 rndstack:distill 转正。

## 为什么

照着症状改，往往只是把问题挪了地方，过几天换个样子再出现。排障慢通常不是因为问题难，而是没复现就开始猜、一次改好几处、改完不确认是哪处起作用。

## 做法

1. **先复现。** 写下能稳定触发的最小步骤；时有时无的，先找出让它稳定出现的条件（输入、时序、环境）。
2. **看真实现象。** 读完整的报错和日志，必要时加观测点，不凭印象推断。
3. **缩小。** 把输入、配置、代码改动逐步减半，直到剩下最小的能触发的组合。
4. **二分定位。** 以前好过的，用版本二分（如 `git bisect`）找到引入问题的那次改动。
5. **一次只改一处**，改完重跑复现步骤确认；没修好就撤回再试下一个。
6. **补检查。** 把复现步骤写成测试或断言，确认修之前失败、修之后通过。写一句根因记录：是什么、为什么当时没发现。

## 规则

- 先让它稳定失败，再动手修。（来源：Agans 2002 规则 "Make It Fail"）
- 别猜，看实际发生了什么。（来源：Agans 2002 规则 "Quit Thinking and Look"）
- 分而治之，把搜索范围逐次减半。（来源：Agans 2002；Zeller & Hildebrandt 2002 的增量调试）
- 一次只改一处。（来源：Agans 2002 规则 "Change One Thing at a Time"）
- 修完确认问题确实因你的改动而消失。（来源：Agans 2002 规则 "If You Didn't Fix It, It Ain't Fixed"）

## 来源

以下是外部资料，不是实战出处。转正时每条规则要换成或补上一次真实发生的事。

- Agans D. J. (2002). *Debugging: The 9 Indispensable Rules for Finding Even the Most Elusive Software and Hardware Problems*. AMACOM.
- Zeller A., Hildebrandt R. (2002). Simplifying and Isolating Failure-Inducing Input. *IEEE TSE* 28(2). https://doi.org/10.1109/32.988498
- Git 文档：git-bisect. https://git-scm.com/docs/git-bisect
