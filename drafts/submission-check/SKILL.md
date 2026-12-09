---
name: submission-check
description: 投稿前检查。论文或报告提交给期刊、会议或评审方之前，逐项核对格式、作者与利益声明、AI 参与披露、报告规范清单和补充材料。用户说"准备投稿""投之前查一遍"时使用。
---

# 投稿前检查

> 草稿：未经实战。下面的规则取自外部资料，还没在真实项目里用过。照着做，并把不合用的地方记进会话记录；用过之后按 rndstack:distill 转正。

## 为什么

被退稿的原因里有一部分和内容无关：超页、缺声明、清单没填、补充材料打不开。这些在投稿前十分钟就能查出来，被退回再改要多等一轮。

## 做法

1. **找到这次投稿的要求。** 下载目标期刊或会议当期的作者须知和清单（不要用往年的），列成一张核对表。
2. **格式。** 模板、页数（正文和附录分开数）、匿名要求（作者信息、致谢、自引写法、文件元数据）。
3. **声明。** 作者贡献、利益冲突、资助、数据和代码可用性、伦理审批。
4. **AI 参与。** 按投稿方的政策写明哪些环节用了 AI 工具、怎么用的；AI 不列为作者。
5. **报告规范。** 按研究类型找对应的报告规范清单（临床试验、观察研究、机器学习等），逐项填并在正文标出位置。
6. **补充材料。** 链接能打开、匿名、和正文引用的编号一致。

## 规则

- 作者须对论文负责并能回应质疑；AI 工具不满足这个条件，不能列为作者，使用情况要在文中披露。（来源：COPE 立场声明；ICMJE 建议）
- 利益冲突和资助来源全部披露。（来源：ICMJE 建议）
- 按研究类型使用对应的报告规范。（来源：EQUATOR Network）
- 填写会议要求的论文清单，并在清单里指向正文位置。（来源：NeurIPS Paper Checklist）

## 来源

以下是外部资料，不是实战出处。转正时每条规则要换成或补上一次真实发生的事。

- ICMJE. Recommendations for the Conduct, Reporting, Editing, and Publication of Scholarly Work in Medical Journals. https://www.icmje.org/recommendations/
- COPE (2023). Authorship and AI tools: COPE position statement. https://publicationethics.org/cope-position-statements/ai-author
- EQUATOR Network. Enhancing the QUAlity and Transparency Of health Research. https://www.equator-network.org/
- NeurIPS. Paper Checklist Guidelines. https://neurips.cc/public/guides/PaperChecklist

<!-- skill-links:start（由 scripts/skill-tree.py 生成，不要手改；关系改 scripts/skill-tree.txt） -->
## 在技能树里的位置

分支：写作与发表 · 层：T3 进阶 · 主要阶段：7 交付 · 状态：草稿（未经实战，不随插件安装）

- 前置：`rndstack:report-to-paper`，交来论文稿（必须先有）
- 后续：rebuttal（草稿，见本仓库 drafts/rebuttal/SKILL.md），交给它投出的稿件和审稿意见
- 连招“报告到投稿”第 6/7 招：上一招 `rndstack:latex-report`；下一招 rebuttal（草稿，见本仓库 drafts/rebuttal/SKILL.md）
- 正在走连招时：这一招做完，说一句“第几招完成，交出了什么；下一招是什么”，直接进入下一招；下一招要用户拍板、代价大或交付停在 PR 时停下等用户。细则见 `rndstack:start` 同目录的 `combos.md`。
<!-- skill-links:end -->
