---
name: flow
description: RnDStack 总流程。说明一个想法从提出到交付要经过哪些阶段、每个阶段用 gstack 还是 pstack 的哪个技能、阶段之间交接什么。用户问流程本身时使用：有哪些阶段、某个阶段该用哪个技能、阶段之间交接什么、什么条件才能进下一阶段，或输入 /rndstack:flow。要直接开工、接着上次做、或想知道这个项目现在在哪一步，用 rndstack:start。
---

# RnDStack 流程

RnDStack 不重复 gstack 和 pstack 已有的能力，只规定三件事：按什么顺序用它们，阶段之间交接什么，哪些决定必须由人来做。

## 阶段

| 阶段 | 用什么 | 产出 | 进入下一阶段的条件 |
|---|---|---|---|
| 1. 定题 | gstack `/office-hours` | 设计文档、会话记录 | 用户批准设计文档 |
| 2. 事实核对 | `rndstack:evidence-first` | 一页依赖事实记录 | 设计所依赖的外部接口都有依据 |
| 3. 评审 | gstack `/autoplan` | 评审记录、待决事项 | 用户在最终关口答复（见 `rndstack:decision-gate`） |
| 4. 定稿 | `rndstack:consolidate-spec` | 合并后的单一正文、评审存档 | 正文里没有互相取代的说法 |
| 5. 实现 | pstack `/pstack:poteto-mode`，配合 `/pstack:tdd`、`/pstack:architect`；收尾用 gstack `/build-check` 跑到全绿 | 代码和测试 | 测试通过，行为有证据 |
| 6. 检查 | gstack `/review`、`/qa`；改动碰到共享代码时加 pstack `blast-radius` | 审查发现及修复 | 没有未处理的阻塞问题 |
| 7. 交付 | gstack `/gstack-ship` | PR | 用户合并 |
| 8. 沉淀 | `rndstack:distill`，素材来自 pstack `reflect`、gstack `/retro` | 新的或更新的 RnDStack 技能 | 经验已写成可复用的规则 |

全程用 `rndstack:session-log` 把过程记进仓库。

这个技能只规定流程，不检查环境，不看项目现状，也不替你进入哪个阶段。这三件事由 `rndstack:start` 做：它查工具是否就绪，从仓库里的证据判断当前在哪个阶段，然后直接进入。阶段怎么定义以这里为准，`rndstack:start` 不另写一套。

## 按情况加用的 gstack、pstack 技能

上表是每个阶段必走的那一个。下面这些只在右栏的情况出现时加用，不出现就不用。括号里是 gstack 的包名：`core` 之外的包默认不装，要 `./setup --pack ops,dev-tools,release`（云端的安装脚本已经带上，见 `rndstack:cloud-setup`）。

| 阶段 | 加用什么 | 什么情况下 |
|---|---|---|
| 1 定题 | gstack `/spec`（dev-tools） | 值不值得做已经没有疑问，只是要求还含糊：直接把它写成可执行的规格，不走 `/office-hours` |
| 2 事实核对 | pstack `how`、`why` | 依赖的是自己仓库里的旧代码：`how` 查它实际怎么跑，`why` 查当初为什么这样定。见 `rndstack:evidence-first` |
| 2 事实核对 | gstack `/digital-twin`（dev-tools） | 依赖的外部接口要密钥或线上环境才能调通 |
| 3 评审 | gstack `/plan-ceo-review`、`/plan-eng-review` | 改动小，只需要一个角度，不值得跑完整的 `/autoplan` |
| 3 评审 | gstack `/codex`（dev-tools） | 一项"用户挑战"需要另一个模型的独立意见。见 `rndstack:decision-gate` |
| 5 实现 | pstack `swarm`、`arena` | 分块并行用 `swarm`；同一块没有把握、要几版比着选用 `arena`。切分和验收仍按 `rndstack:delegate-verify` |
| 5 实现 | gstack `/freeze`、`/unfreeze` | 这一轮只许动一个目录（研究目录、某一块自己的目录） |
| 6 检查 | pstack `interrogate` | 正确性要紧、一名审查者不够：多个模型对抗审查 |
| 6 检查 | gstack `/design-review`（design） | 界面类成品要从用户角度评审、列清单逐条改。见同目录 `user-review.md` |
| 6 检查 | gstack `/qa-only`（dev-tools） | 只要问题清单、不许它动手修（例如代码正由别的代理在改） |
| 7 交付 | gstack `/document-release`（release） | PR 开出之后，文档要跟着这次改动更新 |
| 7 交付 | gstack `/land-and-deploy`、`/canary`（release） | 用户明确要求合并并部署时才用。没有这句话，交付停在 PR |
| 全程 | pstack `show-me-your-work` | 用户不在场的长时间运行：逐条记下决定和证据。见 `rndstack:handoff` |
| 全程 | pstack `recall`、`ketchup`，gstack `/context-save`、`/context-restore`（ops） | 隔了一段时间回来接着做：给自己还原现场用 `recall` 或 `/context-restore`，给用户补进度用 `ketchup` |

- **加用不替代必走的那一个。** 用了 `/qa-only` 不等于过了 `/review`；用了 `/spec` 仍要用户批准才进第 2 阶段。
- **外部技能改名或挪包会让这张表过期。** 每个点到的名字都登记在 `scripts/external-skills.txt`，`scripts/external-skills.py` 查登记和正文是否一致，每周对着上游再查一遍；新点名一个外部技能时按 `rndstack:distill` 的步骤登记。

## 规则

- **第 2 阶段不能跳到第 3 阶段之后。** 评审再细，也发现不了设计建立在不存在的接口上；只有去读真实的代码才能发现。
- **分工**：gstack 负责两头（想清楚、检查、交付），pstack 负责中间（写代码）。两者不冲突，不要用一个去替代另一个。
- **每个阶段结束都提交并推送。** 云端环境是临时的，没推送的工作会丢。
- **每一轮都走完第 8 阶段，不等用户点名。** 一轮开发收尾时列出要同步的每一个去处（成果仓库、方法仓库、文档），逐个推送并报告提交号。这一轮确实没有新的方法经验，就明说"本轮无新增"，不悄悄跳过。用户第一次提出"以后每次都要做某事"时，当场写进长期记忆或项目说明，不靠这次会话记住。
- **点到上游技能就正式调用，不是读了照做。** 表里写着 gstack、pstack 的某个技能，就用平台的技能调用方式启动它（Claude Code 里是 Skill 工具或斜杠命令），让它自己的开场检查、升级提示和报告都跑到。一次真实的经过：一整轮策划下来，用户问"调用了哪些技能"，答案是一个都没有正式调用，全是读了文件手工照做，上游的检查和升级一样没触发。确实调不了（平台没有、技能不适用于这类成果）时，在报告里写明"某某是手工照做的"。每轮收尾列一张表：调用了哪些技能、各用在哪。
- **改变用户已定方向的建议不自动采纳**，统一留到关口由用户决定。

## 在已有定稿上做增量改版

项目已经有一份评审过的定稿，用户又提出一批新要求时，不必把完整流程重跑一遍：

1. 写一份增量设计，只写变化的部分，注明依据的是哪份定稿。
2. 按角度并行评审（范围、界面、工程），每份评审要求产出可以照做的具体规定，结果各存一个文件，放在 `docs/designs/reviews/`。
3. 主持的一方裁决评审之间的冲突，然后用 `rndstack:consolidate-spec` 合并定稿。
4. 没有跑的评审角度和没有做的交叉审阅，在给用户的总结里明说。

实现阶段的切分和验收见 `rndstack:delegate-verify`。用户要离开或挪到云端时见 `rndstack:handoff`。

## 成果不是代码时

要交的是一套方案或文件（策划、设计方案、规划），不是代码时，八个阶段照走，换三处：

- **第 2 阶段核对的对象**从接口换成方案所依赖的外部事实：产品能力、规范、价格。查不到的照样标"未核实"，并写成前提条件和退路。
- **第 5、6 阶段**的"测试通过"换成文件之间的对应表：上一层的每一条在下一层有落点，用脚本核编号；验收按 `rndstack:delegate-verify`。
- **第 7 阶段**没有 PR，交付是把文件和一页总览交给用户，停在用户选定或批准。

项目目录不是仓库时，建一个本地仓库，每个阶段照样提交：`rndstack:start` 靠它判断阶段。用户要几套方案并排比较时走连招“并排出几套方案”。出处：意外，第一次把这套流程用在不写代码的策划上，阶段表里按测试和 PR 判断的条件都套不上。

## 有人质疑设计里的算法或数字时

质疑的是某个公式、阈值、准确率，而不是功能范围时，不走评审，走 `rndstack:doubt-to-experiment`：把质疑写成假设，预先登记判定规则，用实验回答。研究代码放在单独的研究目录，不改正式代码（用 gstack `/freeze` 把编辑锁在研究目录里，并入时再 `/unfreeze`）；结论出来以后，要并入的部分再回到上面的第 3 到第 7 阶段。

## 开始之前

- 开工用 `rndstack:start`。工具是否装好、gstack 的可选包、pstack 的模型配置，检查清单只在那里，这里不重复。
- 先估算代价再开始重流程：`/autoplan` 完整跑一遍要读几千行评审方法并派出多个独立审阅，耗时和用量都明显高于它自己给出的估计。小改动直接用 `/review` 即可。

<!-- skill-links:start（由 scripts/skill-tree.py 生成，不要手改；关系改 scripts/skill-tree.txt） -->
## 在技能树里的位置

分支：主线·流程 · 层：T0 入口 · 主要阶段：入口

- 入口技能，不在连招里：它把你送进各个连招。
<!-- skill-links:end -->
