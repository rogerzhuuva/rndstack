---
name: bilingual-sync
description: RnD：中英两版文档对照维护：定一份为正本，另一份逐段对应；改一版必须同步另一版，数字、限定语、术语不许走样。要出英文版、中英两版对不上、或翻译后数字和语气变了时使用。
---

# 中英两版同步

> 未经实战：下面的规则取自外部资料，还没在真实项目里用过。照着做，把不合用的地方记进会话记录；用过之后按 rndstack:distill 把出处换成实战里发生的事，用不上的规则删掉，再去掉这一行。

> 和上游的分工：上游没有同类技能。术语对应用`rndstack:glossary` 的术语表；数字由 rndstack:figure-from-script 从同一份结果文件填入两版。

## 为什么

两版各改各的，几轮之后就是两份不同的文档。翻译时最容易出事的不是难词，而是数字抄错、"可能"变成"会"、"在某条件下"被省掉，结论的把握程度在另一种语言里被悄悄抬高了。

## 做法

1. **定正本。** 写明哪一版是正本（通常是先写的那版），另一版是译本。只在正本上改内容，译本只跟随。
2. **段落对齐。** 两版同样的章节和段落顺序，一段对一段，便于并排比。不在译本里增删段落。
3. **术语表先行。** 关键术语的中英对应先定在术语表里，翻译时照表，不临场换词。
4. **数字和符号不手抄。** 数字、单位、公式、引用编号、图表编号从正本原样带过去，或由脚本生成。
5. **限定语一一对应。** 列一张对应表并全篇照用，例如：可能 = may；实验显示 = our experiments show；在该条件下 = under these conditions。不加强也不减弱。
6. **改一版就改另一版。** 同一次提交里两版一起改；提交说明写"两版已同步"。来不及翻的，在译本对应位置标"待同步"而不是留着旧文。
7. **程序核对。** 用脚本比两版：段落数相同、每段出现的数字集合相同、图表和引用编号相同。不一致就报错。
8. **换人复核。** 译本由没参与翻译的人或另开的独立会话对照正本读一遍，专看数字和限定语。

## 规则

- 译文要由译者以外的第二人对照原文修订。（来源：ISO 17100:2015 翻译服务要求，revision 一步）
- 翻译错误按类型检查：准确性（漏译、增译、误译）、术语、数字等分别过。（来源：Lommel 等 2014 的 MQM 多维质量度量）

## 来源

以下是外部资料，不是实战出处。引用凭记忆写，网络受限时没有逐条核对原文；有了实战经验后，每条规则要换成或补上一次真实发生的事。

- ISO 17100:2015. *Translation services — Requirements for translation services*.
- Lommel A., Uszkoreit H., Burchardt A. (2014). Multidimensional Quality Metrics (MQM): A Framework for Declaring and Describing Translation Quality Metrics. *Tradumàtica* 12.

<!-- skill-links:start（由 scripts/skill-tree.py 生成，不要手改；关系改 scripts/skill-tree.txt） -->
## 在技能树里的位置

分支：写作与发表 · 层：T2 主动 · 主要阶段：7 交付

- 前置：`rndstack:glossary`，交来中英术语对应表（推荐先做，没有就在这里补）
- 连招“报告到投稿”第 5/9 招：上一招 `rndstack:report-to-paper`；下一招 `rndstack:research-doc-review`
- 连招“报告到汇报”第 4/4 招：上一招 `rndstack:slides-from-report`；收招
- 正在走连招时：这一招做完，说一句“第几招完成，交出了什么；下一招是什么”，直接进入下一招；下一招要用户拍板、代价大或交付停在 PR 时停下等用户。细则见 `rndstack:start` 同目录的 `combos.md`。
<!-- skill-links:end -->
