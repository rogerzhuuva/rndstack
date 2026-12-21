---
name: prior-work-ledger
description: RnD：前期成果台账：项目里用到的每样既有成果（代码、数据、模型、论文、专利、图）记清来自哪里、谁的、什么许可、本项目新做了什么。写申报书、阶段报告、验收材料前，或要区分继承的和新做的时使用。
---

# 前期成果台账

> 未经实战：下面的规则取自外部资料，还没在真实项目里用过。照着做，把不合用的地方记进会话记录；用过之后按 rndstack:distill 把出处换成实战里发生的事，用不上的规则删掉，再去掉这一行。

> 和上游的分工：gstack、pstack 面向软件开发，没有科研项目管理的同类技能。各单位、各计划的模板和要求不同，以用户给的申报指南、任务书和管理办法原文为准，这里只给通用做法。

## 为什么

科研项目几乎都站在前期工作上。不记清楚，到写报告时就分不出哪些是本项目的成果：把以前的成果算进来是重复申报，把别人的算进来是侵权或学术不端，把本项目新做的漏掉则是吃亏。事后回忆往往说不清。

## 做法

1. **建台账。** `docs/prior-work.md`，一行一项：名称、类型（代码、数据、模型、论文、专利、软著、设备、图表）、来源（哪个项目、哪个仓库、哪篇文献）、权属（本单位、合作方、第三方、开源）、许可或协议、取得日期和版本。
2. **写清本项目的增量。** 每项旁边写：原样使用、修改了什么、在它基础上新做了什么。新做的部分指到本项目仓库里的位置和提交。
3. **用到就登记。** 引入一项既有成果的同一次提交里加一行，不等到写报告时补。
4. **查许可。** 第三方和开源的，读许可条文原文再用（做法同 rndstack:evidence-first 关于许可素材的规则）；有限制的在台账里标出。
5. **写材料时照台账分。** 申报书的"研究基础"只列台账里的前期成果；阶段报告和验收材料的"本项目成果"只列增量，且每项有本项目期内的证据。
6. **署名和贡献。** 多人多单位的成果，记下各自的贡献类型，成果归属有分歧的尽早提给用户。

## 规则

- 申报材料要单独说明此前资助取得的成果，并与本次拟做的工作区分。（来源：NSF《PAPPG》项目描述中 "Results from Prior NSF Support" 的要求）
- 用统一的贡献类型记录每个人对成果的贡献。（来源：Brand 等 2015 的 CRediT 贡献者角色分类）

## 来源

以下是外部资料，不是实战出处。引用凭记忆写，网络受限时没有逐条核对原文；有了实战经验后，每条规则要换成或补上一次真实发生的事。

- National Science Foundation. *Proposal & Award Policies & Procedures Guide (PAPPG)*, Chapter II.D.2 Project Description. https://www.nsf.gov/policies/pappg
- Brand A. et al. (2015). Beyond authorship: attribution, contribution, collaboration, and credit. *Learned Publishing* 28(2). https://doi.org/10.1087/20150211

<!-- skill-links:start（由 scripts/skill-tree.py 生成，不要手改；关系改 scripts/skill-tree.txt） -->
## 在技能树里的位置

分支：科研项目 · 层：T1 被动 · 主要阶段：全程

- 后续：`rndstack:proposal-draft`，交给它前期成果台账
- 后续：`rndstack:ip-disclosure`，交给它权属和前期成果台账
- 连招“立项到验收”第 2/10 招：上一招 `rndstack:research-question`；下一招 `rndstack:proposal-draft`
- 正在走连招时：这一招做完，说一句“第几招完成，交出了什么；下一招是什么”，直接进入下一招；下一招要用户拍板、代价大或交付停在 PR 时停下等用户。细则见 `rndstack:start` 同目录的 `combos.md`。
<!-- skill-links:end -->
