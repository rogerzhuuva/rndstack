---
name: model-routing
description: RnD：什么活用什么模型：按难度、代价和出错后果选大模型还是小模型，关键结论换一个模型交叉验证。用户问"这个用哪个模型""要不要换个模型再看一遍"，或给子代理指定模型时使用。
---

# 模型分派

> 未经实战：下面的规则取自外部资料，还没在真实项目里用过。照着做，把不合用的地方记进会话记录；用过之后按 rndstack:distill 把出处换成实战里发生的事，用不上的规则删掉，再去掉这一行。

> 和上游的分工：pstack `setup-pstack` 把各角色用的模型和推理预算写成常驻规则；gstack `/codex` 调另一家的模型做第二意见，benchmark-models 比各模型跑 gstack 技能的效果。这个技能只讲判断：哪类活配哪档模型、什么时候必须换模型验证。

## 为什么

全用最强的模型又慢又贵，全用最小的会在难处出错还看不出来。更隐蔽的问题是让同一个模型既写又审：它对自己的产出有偏好，查不出自己会犯的那类错。

## 做法

1. **按活分三档。** 机械的（检索、改格式、批量套模板）用小而快的；一般实现和写作用中档；定方案、评审、疑难排障、裁决冲突用最强的。
2. **按出错后果上调。** 结果不可逆、要对外、或别人会基于它继续做的，上调一档。
3. **交任务时写明模型。** 给子代理的任务说明里写用哪档、为什么；跑完发现小模型答不好的，记下换档，不反复重试。
4. **关键结论交叉验证。** 定稿的核心判断、要发表的数字、安全相关的结论，换一个不同来源的模型独立做一遍或审一遍，不告诉它前一个的答案；不一致的地方交给人或用程序核验（rndstack:verification-gate）。
5. **环境里只有一种模型时**（例如公司内网只接了一家），交叉验证改为：新开不带上下文的会话独立重做，或者用程序、测试核验。并说明没有做跨模型验证。

## 规则

- 从够用的最小模型起步，按效果需要再升级；难的推理和代理任务用更强的模型。（来源：Anthropic 文档 "Choosing the right model"）
- 模型当评审时偏向自己生成的内容，评审要换模型或换独立会话。（来源：Panickssery 等 2024）
- 模型评审有位置偏差、啰嗦偏差等系统性偏差，重要结论不能只靠一个模型评。（来源：Zheng 等 2023）

## 来源

以下是外部资料，不是实战出处。引用凭记忆写，网络受限时没有逐条核对原文；有了实战经验后，每条规则要换成或补上一次真实发生的事。

- Anthropic. Choosing the right model. https://docs.anthropic.com/en/docs/about-claude/models/choosing-a-model
- Panickssery A., Bowman S. R., Feng S. (2024). LLM Evaluators Recognize and Favor Their Own Generations. *NeurIPS 2024*. https://arxiv.org/abs/2404.13076
- Zheng L. et al. (2023). Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena. *NeurIPS 2023 Datasets and Benchmarks*. https://arxiv.org/abs/2306.05685

<!-- skill-links:start（由 scripts/skill-tree.py 生成，不要手改；关系改 scripts/skill-tree.txt） -->
## 在技能树里的位置

分支：代理编排 · 层：T1 被动 · 主要阶段：全程

- 协同：`rndstack:delegate-verify`，派活时写明用哪档模型，关键结论换模型验收
- 连招“放手自动做”第 5/10 招：上一招 `rndstack:long-run-guard`；下一招 `rndstack:delegate-verify`
- 正在走连招时：这一招做完，说一句“第几招完成，交出了什么；下一招是什么”，直接进入下一招；下一招要用户拍板、代价大或交付停在 PR 时停下等用户。细则见 `rndstack:start` 同目录的 `combos.md`。
<!-- skill-links:end -->
