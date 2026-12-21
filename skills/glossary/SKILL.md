---
name: glossary
description: RnD：术语表：项目里的关键概念各定一个叫法和一句定义，文档、代码、交给代理的任务说明都用同一套。发现同一个东西有几种叫法、或几个代理要分头写同一批材料时使用。
---

# 术语表

> 未经实战：下面的规则取自外部资料，还没在真实项目里用过。照着做，把不合用的地方记进会话记录；用过之后按 rndstack:distill 把出处换成实战里发生的事，用不上的规则删掉，再去掉这一行。

> 和上游的分工：pstack 的 principle-model-the-domain 讲代码里怎样给领域建模；rndstack:delegate-verify 的 parallel-writing.md 讲并行写作合并时用重定向表处理重名。这个技能管事前：开工时就把叫法定下来。

## 为什么

同一个东西在需求里叫"设备"、设计里叫"终端"、代码里叫 node，读的人要自己对应，代理则会当成三样东西。叫法不统一的代价在合并时才出现：引用落空、重复实现、数字对不上。

## 做法

1. **收集。** 从需求、设计文档、代码标识符里列出关键名词，尤其是出现了两种以上叫法的。
2. **每个概念定一个叫法。** 写一行：叫法、一句话定义、不要用的别名、代码里对应的标识符、（有英文版时）英文对应词。
3. **放在固定位置。** `docs/glossary.md`，设计文档开头链接到它。
4. **交任务时带上。** 给子代理的任务说明里附术语表，并要求"遇到表里没有的新概念先报回来，不自己起名"。
5. **改叫法走一次全局替换。** 改术语表的同一次提交里把文档和代码一起改掉，旧叫法记进别名一栏。
6. **定期查。** 阶段结束时在仓库里搜别名一栏的词，有结果就改。

## 规则

- 团队在口头、文档和代码里用同一套领域语言。（来源：Evans 2003《Domain-Driven Design》"Ubiquitous Language"）
- 一个概念一个术语，一个术语一个概念；定义用一句话指明上位概念和区别特征。（来源：ISO 704:2022 术语工作原则与方法）
- 废弃的别名要列出来，便于检索和替换。（来源：ISO 704:2022 关于同义词与弃用术语的处理）

## 来源

以下是外部资料，不是实战出处。引用凭记忆写，网络受限时没有逐条核对原文；有了实战经验后，每条规则要换成或补上一次真实发生的事。

- Evans E. (2003). *Domain-Driven Design: Tackling Complexity in the Heart of Software*. Addison-Wesley.
- ISO 704:2022. *Terminology work — Principles and methods*.

<!-- skill-links:start（由 scripts/skill-tree.py 生成，不要手改；关系改 scripts/skill-tree.txt） -->
## 在技能树里的位置

分支：协作与决策 · 层：T1 被动 · 主要阶段：全程

- 后续：`rndstack:bilingual-sync`，交给它中英术语对应表
- 协同：`rndstack:delegate-verify`，任务说明带术语表，合并时少处理重名
- 连招“新环境新项目”第 4/6 招：上一招 `rndstack:secrets-hygiene`；下一招 `rndstack:project-memory`
- 正在走连招时：这一招做完，说一句“第几招完成，交出了什么；下一招是什么”，直接进入下一招；下一招要用户拍板、代价大或交付停在 PR 时停下等用户。细则见 `rndstack:start` 同目录的 `combos.md`。
<!-- skill-links:end -->
