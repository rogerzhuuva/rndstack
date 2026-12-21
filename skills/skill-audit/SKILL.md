---
name: skill-audit
description: RnD：技能审计：按会话记录统计每个技能近半年用了几次、有没有被纠正，据此删除、合并或改写，落实"半年没用就删"。用户说"清理一下技能""哪些技能没用过"，或技能数接近上限时使用。
---

# 技能审计

> 未经实战：下面的规则取自外部资料，还没在真实项目里用过。照着做，把不合用的地方记进会话记录；用过之后按 rndstack:distill 把出处换成实战里发生的事，用不上的规则删掉，再去掉这一行。

> 和上游的分工：gstack `/write-skill` 管怎样写一个技能，pstack `reflect` 把当次会话的经验改进技能。rndstack:distill 管新增规则，并规定了"半年没用就删"。这个技能管反方向：定期按用量把技能减下来。

## 为什么

技能只增不减。每个技能的描述都常驻在上下文里，多一个没用的，就多一分挤占和误触发；内容相近的两个技能还会让代理不知道该用哪个。没有数据时，谁也不敢删别人写的技能。

## 做法

1. **取数。** 从会话记录（`docs/` 下各会话文件）和提交历史里统计近半年每个技能的：被调用次数、最后一次使用日期、用了之后被用户纠正或返工的次数。会话记录里没记技能用量的，从这次起在 rndstack:session-log 里记一行"本次用到的技能"。
2. **列表。** 一行一个技能：次数、最后使用、纠正次数、正文字节数、有无同类上游技能。
3. **分四类处置。** 半年没用且无人反对：删。用得少但和另一个技能相近：并入那个。常用但常被纠正：改写（按 rndstack:distill 补上被纠正的那条）。常用且稳定：不动。
4. **查触发。** 没被用的技能先看是不是描述写得触发不了：对照 `scripts/triggers.txt` 里它的句子，是场景真的没出现，还是出现了却没触发。后者改描述，不删。
5. **未经实战的技能同样审。** 开头还标着“未经实战”、半年没有等到实战机会的技能，以及还没写的草稿和灰格，问用户是否还要留。
6. **交用户定。** 删除和合并清单通过 rndstack:decision-gate 一次交给用户；删的是用户写的规则时尤其要问。
7. **动手。** 按 rndstack:distill 第 6 步改 `scripts/skill-tree.txt`、删图标、重新生成技能树，改版本号并写进 CHANGELOG，说明删除依据（用量数据）。

## 规则

- 技能的名称和描述会预先载入上下文，数量多了要靠精炼的描述和按需加载来控制占用。（来源：Anthropic Agent Skills 文档的渐进披露设计）
- 技能要用真实使用情况来迭代：观察代理实际怎样用，再改。（来源：Anthropic Agent Skills 文档 "Skill authoring best practices"）
- 半年没用到的规则删掉。（来源：本仓库 rndstack:distill 的既有约定，非外部资料）

## 来源

以下是外部资料，不是实战出处。引用凭记忆写，网络受限时没有逐条核对原文；有了实战经验后，每条规则要换成或补上一次真实发生的事。

- Anthropic. Agent Skills 文档：Overview. https://docs.anthropic.com/en/docs/agents-and-tools/agent-skills/overview
- Anthropic. Agent Skills 文档：Skill authoring best practices. https://docs.anthropic.com/en/docs/agents-and-tools/agent-skills/best-practices

<!-- skill-links:start（由 scripts/skill-tree.py 生成，不要手改；关系改 scripts/skill-tree.txt） -->
## 在技能树里的位置

分支：沉淀与记忆 · 层：T3 进阶 · 主要阶段：8 沉淀

- 前置：`rndstack:session-log`，交来会话记录里的技能用量（必须先有）
- 连招“出错到规则”第 4/4 招：上一招 `rndstack:distill`；收招
- 正在走连招时：这一招做完，说一句“第几招完成，交出了什么；下一招是什么”，直接进入下一招；下一招要用户拍板、代价大或交付停在 PR 时停下等用户。细则见 `rndstack:start` 同目录的 `combos.md`。
<!-- skill-links:end -->
