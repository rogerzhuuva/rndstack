---
name: incident-review
description: 事故复盘：故障、实验翻车、大返工之后，按时间线还原经过，找出让它发生和让它没被及早发现的条件，定出改进项，交给 distill 写成规则。用户说"复盘一下""这次为什么会这样"时使用。
---

# 事故复盘

> 草稿：未经实战。下面的规则取自外部资料，还没在真实项目里用过。照着做，并把不合用的地方记进会话记录；用过之后按 rndstack:distill 转正。

> 和上游的分工：gstack `/retro` 是每周一次的工程回顾，pstack `reflect` 从当前对话里提炼经验并改到技能上。这份草稿针对单次事故：先把经过和原因弄清，产出再交 rndstack:distill 落成规则。根因由草稿 root-cause 找。

## 为什么

事故之后最自然的反应是修好就走，或者归结为"某人不小心"。前者让同样的事再来一次，后者让人以后不敢说实话。复盘要回答的是：系统里的什么条件让这个错误能发生、而且没有被更早拦住。

## 做法

1. **趁热做。** 事故处理完后尽快开始，材料是会话记录、提交历史、日志、当时的对话，不靠回忆。
2. **写影响。** 坏了什么、多久、返工了多少、谁受影响。用数。
3. **还原时间线。** 按时间列：发生了什么、当时知道什么、据此做了什么决定。只写事实，不评价。
4. **找原因，至少三层。** 直接原因（哪一步错了）；为什么当时这样做看起来合理（信息、工具、流程缺了什么）；为什么没被及早发现（哪道检查本该拦住而没拦住）。
5. **对事不对人。** 写"任务说明里没写覆盖范围"，不写"代理偷懒"或"某人粗心"。
6. **列哪些做对了。** 是什么让损失没有更大，这些要保留。
7. **定改进项。** 每项具体、有负责人、可验证是否完成。优先能用程序拦住的（检查脚本、测试、钩子），其次才是"以后注意"式的规则。
8. **交出去。** 复盘记录存 `docs/incidents/<日期>-<主题>.md`；可复用的教训交 rndstack:distill 判断是否写进技能；改进项进待办并跟踪到关闭。

## 规则

- 复盘不追究个人，聚焦于找出促成事故的系统性原因。（来源：Beyer 等 2016《Site Reliability Engineering》第 15 章 "Postmortem Culture"）
- 人在当时的处境下做出的决定通常是合理的，要弄清的是处境，而不是事后责备。（来源：Allspaw 2012 "Blameless PostMortems and a Just Culture"）
- 每次复盘产出有负责人的行动项并跟踪完成，否则等于没做。（来源：同 SRE 第 15 章）

## 来源

以下是外部资料，不是实战出处。引用凭记忆写，网络受限时没有逐条核对原文；转正时每条规则要换成或补上一次真实发生的事。

- Beyer B. et al. (2016). *Site Reliability Engineering*. O'Reilly. Ch. 15. https://sre.google/sre-book/postmortem-culture/
- Allspaw J. (2012). Blameless PostMortems and a Just Culture. Etsy Code as Craft. https://www.etsy.com/codeascraft/blameless-postmortems

<!-- skill-links:start（由 scripts/skill-tree.py 生成，不要手改；关系改 scripts/skill-tree.txt） -->
## 在技能树里的位置

分支：沉淀与记忆 · 层：T2 主动 · 主要阶段：8 沉淀 · 状态：草稿（未经实战，不随插件安装）

- 前置：root-cause（草稿，见本仓库 drafts/root-cause/SKILL.md），交来根因结论（推荐先做，没有就在这里补）
- 连招“出错到规则”第 2/4 招：上一招 root-cause（草稿，见本仓库 drafts/root-cause/SKILL.md）；下一招 `rndstack:distill`
- 正在走连招时：这一招做完，说一句“第几招完成，交出了什么；下一招是什么”，直接进入下一招；下一招要用户拍板、代价大或交付停在 PR 时停下等用户。细则见 `rndstack:start` 同目录的 `combos.md`。
<!-- skill-links:end -->
