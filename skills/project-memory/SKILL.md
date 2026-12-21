---
name: project-memory
description: RnD：长期记忆和项目说明文件（CLAUDE.md、AGENTS.md、记忆目录）里写什么、不写什么、何时清理。用户说"记住这个""以后都这样做"，或说明文件越写越长、代理不照着做时使用。
---

# 项目记忆

> 未经实战：下面的规则取自外部资料，还没在真实项目里用过。照着做，把不合用的地方记进会话记录；用过之后按 rndstack:distill 把出处换成实战里发生的事，用不上的规则删掉，再去掉这一行。

> 和上游的分工：gstack `/learn` 管它自己存的项目经验，`/context-save` 存当前工作现场；pstack `recall` 从历史对话里还原上下文。rndstack:session-log 记一次会话的经过。这个技能管跨会话常驻的那部分：每次都会被读进来的说明文件该放什么。

## 为什么

说明文件每次会话都整篇读入，写得越多，每条被遵守的可能越低，还挤占干活用的上下文。常见的结局是：重要的三条规则埋在两百行过期的备忘里，没人照做，也没人敢删。

## 做法

1. **分三处放。** 每次都要用、且不看就会做错的（构建和测试命令、目录约定、禁止做的事）进项目说明文件；一次会话的经过和决定进会话记录；某类任务才用的做法写成技能或参考文件，用到才读。
2. **写进去之前问三句。** 代理不看这条会做错吗？仓库里（代码、配置、别的文档）是否已经写了？半年后还成立吗？有一句答"否"就不写进常驻文件。
3. **写法。** 一条一句，祈使句，具体到能照做（"提交前运行 make check"，不是"注意质量"）。写原因时一句带过。易变的事实写日期。
4. **不放秘密。** 密钥、口令、内部地址不进说明文件（`rndstack:secrets-hygiene`）。
5. **用户说"记住"时。** 先判断该放哪一处；是个人偏好的放用户级记忆，是项目约定的放项目级，并告诉用户放在了哪。
6. **定期清理。** 每到沉淀阶段读一遍说明文件：过期的删，重复的并，变成了代码或检查脚本的删，超过一屏半的拆到参考文件。删之前看一眼 git 历史，知道它当初为什么写。
7. **规则没被遵守时。** 先看是不是太长、太模糊或互相矛盾，改写或挪到更显眼处；能用程序强制的（钩子、检查脚本）就不靠文字。

## 规则

- 项目记忆文件保持具体、简短、有结构，定期复查并删掉过时内容；大文件拆分后按需引入。（来源：Claude Code 文档 "Manage Claude's memory"）
- 上下文是有限资源，只放当前任务需要的高信号内容，其余留在外部按需取用。（来源：Anthropic 2025 "Effective context engineering for AI agents"）

## 来源

以下是外部资料，不是实战出处。引用凭记忆写，网络受限时没有逐条核对原文；有了实战经验后，每条规则要换成或补上一次真实发生的事。

- Anthropic. Claude Code 文档：Manage Claude's memory. https://docs.anthropic.com/en/docs/claude-code/memory
- Anthropic (2025). Effective context engineering for AI agents. https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents

<!-- skill-links:start（由 scripts/skill-tree.py 生成，不要手改；关系改 scripts/skill-tree.txt） -->
## 在技能树里的位置

分支：沉淀与记忆 · 层：T2 主动 · 主要阶段：全程

- 协同：`rndstack:session-log`，常驻的规则放说明文件，一次会话的经过放会话记录
- 连招“新环境新项目”第 5/6 招：上一招 `rndstack:glossary`；下一招 `rndstack:start`
- 正在走连招时：这一招做完，说一句“第几招完成，交出了什么；下一招是什么”，直接进入下一招；下一招要用户拍板、代价大或交付停在 PR 时停下等用户。细则见 `rndstack:start` 同目录的 `combos.md`。
<!-- skill-links:end -->
