---
name: research-question
description: 把模糊的课题收敛成可检验的研究问题和假设树，写明什么结果算支持、什么算否定，以及不研究什么。用户说"我想研究一下某某""这个方向能做什么"，或课题说不清要回答什么问题时使用。
---

# 收敛研究问题

> 草稿：未经实战。下面的规则取自外部资料，还没在真实项目里用过。照着做，并把不合用的地方记进会话记录；用过之后按 rndstack:distill 转正。

> 和上游的分工：gstack `/office-hours` 面向产品和需求验证，pstack 的 sharpen、reframe 改写任务描述。这份草稿面向研究课题：产出是可检验的问题、假设和边界，交给 rndstack:doubt-to-experiment 和草稿 baseline-first。

## 为什么

"研究一下某某"没有做完的时候。问题不收敛，实验就会变成有什么数据跑什么，结果出来后再找能讲的故事；也没法判断一个负结果是否已经回答了问题。

## 做法

1. **写一句话的问题。** 不带术语，外行能懂。写不出来说明还没想清楚，先和用户谈。
2. **答这几问。** 现在是怎么做的、局限在哪；新在哪、凭什么认为能成；谁在乎，成了有什么不同；风险是什么；要多久多少资源；中期和最终怎样检验成没成。
3. **拆成假设树。** 主问题下列出两到四个互斥的假设，每个假设写出它预言会看到什么。找一个能让它们给出不同预言的实验。
4. **写判定规则。** 什么结果支持哪个假设、什么结果算都不支持。在看到数据之前写下。
5. **划边界。** 明确写"不研究什么"和为什么，至少三条。
6. **查可行性。** 数据拿得到吗、算力够吗、时间内做得完吗、有没有伦理或许可问题。任一条不行就缩小问题。
7. **交用户批准。** 一页纸：问题、假设、判定规则、边界、资源。批准后才进事实核对。

## 规则

- 立项前回答一组固定问题：做什么、现状、新意、谁在乎、风险、代价、怎样检验。（来源：Heilmeier 问题清单，DARPA）
- 好的研究问题可行、有趣、新颖、合乎伦理、有意义。（来源：Hulley 等《Designing Clinical Research》的 FINER 标准）
- 提出多个对立假设，设计能排除其中一些的判决性实验。（来源：Platt 1964 "Strong Inference"）

## 来源

以下是外部资料，不是实战出处。引用凭记忆写，网络受限时没有逐条核对原文；转正时每条规则要换成或补上一次真实发生的事。

- DARPA. The Heilmeier Catechism. https://www.darpa.mil/about/heilmeier-catechism
- Hulley S. B. et al. (2013). *Designing Clinical Research*, 4th ed. Lippincott Williams & Wilkins. Ch. 2.
- Platt J. R. (1964). Strong Inference. *Science* 146(3642). https://doi.org/10.1126/science.146.3642.347

<!-- skill-links:start（由 scripts/skill-tree.py 生成，不要手改；关系改 scripts/skill-tree.txt） -->
## 在技能树里的位置

分支：研究方法 · 层：T2 主动 · 主要阶段：1 定题 · 状态：草稿（未经实战，不随插件安装）

- 后续：baseline-first（草稿，见本仓库 drafts/baseline-first/SKILL.md），交给它可检验的研究问题
- 后续：proposal-draft（草稿，见本仓库 drafts/proposal-draft/SKILL.md），交给它可检验的研究问题和边界
- 连招“立项到验收”第 1/7 招：起手；下一招 proposal-draft（草稿，见本仓库 drafts/proposal-draft/SKILL.md）
- 正在走连招时：这一招做完，说一句“第几招完成，交出了什么；下一招是什么”，直接进入下一招；下一招要用户拍板、代价大或交付停在 PR 时停下等用户。细则见 `rndstack:start` 同目录的 `combos.md`。
<!-- skill-links:end -->
