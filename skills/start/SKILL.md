---
name: start
description: 一键启动 RnDStack：报技能树概况，查 gstack、pstack 是否就绪，判断项目在哪个阶段、在哪套连招的第几招，接上会话记录，直接进入该做的技能。用户说"一键启动""开始工作""接着上次做""走某某连招"，或输入 /rndstack:start（可带连招名）时使用。只想了解流程用 rndstack:flow。
---

# 一键启动

## 为什么

`rndstack:flow` 讲清了有哪些阶段，但每次开工仍要自己做四件事：确认工具在、想起上次停在哪、找到会话记录、挑对技能。这四件事每次都一样，漏掉任何一件，后面都要返工：工具不在会做到一半才发现，阶段判断错会跳过事实核对，记录没接上会丢掉之前的决定。这个技能把它们按固定顺序做完，然后直接开始干活。

阶段的定义、每个阶段用哪个技能、进入下一阶段的条件，都以 `rndstack:flow` 为准，这里不重复。

## 做法

按顺序做，前一步没做完不做后一步。

### 1. 报一行概况

把下面“概况”那一行原样告诉用户，不输出整棵树。用户说“显示技能树”，或这个项目里还没有会话记录（第一次用）时，再把同目录 `skill-tree.md` 里的整棵树原样输出。

<!-- skill-tree:start（由 scripts/skill-tree.py 生成，不要手改；分组改 scripts/skill-tree.txt） -->
概况：`RnDStack 19/66 个技能（另有草稿 42、灰格 0），9 套连招`

连招（`/rndstack:start <标识或名称>` 一句话启动，做法见同目录的 `combos.md`；带“草稿”的招式照 `drafts/<名>/SKILL.md` 做并说明是草稿，带“灰格”的还没写，照 `scripts/skill-tree.txt` 里它的一句话说明手工做；标了“未就绪”的，一半或更多招式是灰格）：

- **想法到 PR**（`mainline`；11/13 招有现成技能，草稿 2），新功能、新项目：start → /office-hours → evidence-first → /autoplan → decision-gate → consolidate-spec → pstack poteto-mode → delegate-verify → /review → review-triage（草稿） → release-gate（草稿） → /gstack-ship → distill
- **离开再回来**（`relay`；4/4 招有现成技能），用户要离开、电脑会离线、挪到云端：session-log → handoff → cloud-setup → start
- **用实验回答质疑**（`doubt`；3/6 招有现成技能，草稿 3），有人质疑算法、阈值、数字：doubt-to-experiment → baseline-first（草稿） → experiment-log（草稿） → stats-check（草稿） → verification-gate → decision-gate
- **报告到投稿**（`paper`；5/8 招有现成技能，草稿 3），研究做完要发表：literature-scan → report-writing（草稿） → figure-from-script → report-to-paper → research-doc-review → latex-report → submission-check（草稿） → rebuttal（草稿）
- **立项到验收**（`project`；0/7 招有现成技能，草稿 7），申报或承接科研项目：research-question（草稿） → proposal-draft（草稿） → metric-plan（草稿） → progress-report（草稿） → milestone-review（草稿） → test-report（草稿） → acceptance-pack（草稿）
- **定稿后的新要求**（`revise`；2/4 招有现成技能，草稿 2），已有定稿，用户又提一批要求：change-request（草稿） → review-panel（草稿） → decision-gate → consolidate-spec
- **出错到规则**（`incident`；1/4 招有现成技能，草稿 3），故障、实验翻车、返工：root-cause（草稿） → incident-review（草稿） → distill → skill-audit（草稿）
- **并排出几套方案**（`options`；6/6 招有现成技能），用户要几套完整方案并排比较，或要求少做选择、自动执行：start → assumption-ledger → evidence-first → delegate-verify → decision-gate → consolidate-spec
- **放手自动做**（`autopilot`；6/6 招有现成技能），用户说全部自动执行、不用问，一次要连续做很多步：start → assumption-ledger → delegate-verify → progress-card → session-log → distill
<!-- skill-tree:end -->

概况、连招清单和 `skill-tree.md` 都由 `scripts/skill-tree.py` 生成，不手改。

### 2. 检查前提

前提的检查清单只在这里，`rndstack:flow` 不另列。四项逐项查，逐项报结果：

| 查什么 | 怎么查 | 缺了怎么办 |
|---|---|---|
| gstack 已安装 | 可用技能里有 `/office-hours`、`/autoplan`、`/review`、`/gstack-ship`（别的平台上可能带 `gstack-` 前缀，或只有一个列出其余技能的路由技能 `gstack`）；或 `~/.claude/skills/gstack` 存在 | Claude Code：给出 `rndstack:cloud-setup` 安装脚本里装 gstack 的那几行。别的平台：给出 `AGENTS.md`"装到别的平台"里装 gstack 的那一步 |
| gstack 的可选包 | 可用技能里有 `/eval-plan`（ops）、`/codex`（dev-tools）、`/build-check`（release）；或 `~/.claude/skills/gstack/bin/gstack-config get skill_packs` 的输出里有这三个包 | 给出 `~/.claude/skills/gstack/setup --pack ops,dev-tools,release`。这一项缺了不拦开工，只是 `rndstack:flow`"按情况加用"表里标了包名的技能要按 `AGENTS.md` 手工做 |
| pstack 已安装 | 可用技能里有 `pstack:poteto-mode`、`pstack:tdd`（Cursor 里不带 `pstack:` 前缀） | Claude Code：给出 `claude plugin marketplace add cursor/plugins` 和 `claude plugin install pstack@cursor-plugins`。pstack 只出了 Cursor 和 Claude Code 两个版本，在别的平台（WorkBuddy、DeepSeek Harness 等）上报"pstack 不适用，按 `AGENTS.md` 手工做"，不算缺项 |
| pstack 模型已配置 | 存在 `~/.claude/rules/pstack-models.md`（Cursor 是 `~/.cursor/rules/pstack-models.mdc`）；pstack 不适用时跳过 | 请用户运行 `/pstack:setup-pstack` |

- 报告写成"已就绪某某；缺某某，修法是某某"。全部就绪也写一行，不省略。
- 有缺项时停下来问用户：现在装，还是这一步按 `AGENTS.md` 的对照表手工做。不替用户往本机装东西。只缺"gstack 的可选包"这一项时不停，报告里写明后继续。
- 第一次使用 pstack 要先配置模型，所以"pstack 模型已配置"缺了算缺项。
- 云端会话里缺工具，按 `rndstack:cloud-setup` 处理。
- 按上表的修法装不上，因为 gstack 或 pstack 的原址已经取不到时，改从备份装，做法见 `AGENTS.md` 的"上游备份"，报告里写明用的是备份和它的版本。
- 没有 `/gstack-ship`，只有不带 `gstack-` 前缀的旧名，说明 gstack 是改名之前的旧版：请用户运行 `/gstack-upgrade`。Claude Code 里不带前缀的那个是它自带的命令，不是 gstack 的。
- 有 `~/.claude/rndstack/update.log` 就报它最后三行（自动更新的结果，见同目录 `auto-update.md`）。其中有“内网模式”时照报，并且本表的修法都换成仓库 `docs/intranet.md` 的离线包或内部镜像，后面的工作按 `AGENTS.md` 的“内网或没有外网时”换做法。
- gstack 装了但技能调不起来，先跑 `~/.claude/skills/gstack/bin/gstack-doctor`，它逐项给出修法。

### 3. 判断项目在哪个阶段

用户点名了一套连招时（例如 `/rndstack:start paper`、"走报告到投稿这套连招"），不按下表判断，改读同目录的 `combos.md` 照做。

先读最近一份会话记录开头的阶段和状态（位置见 `rndstack:session-log`），再用下表的证据核对。从第 1 阶段往下查，停在第一个"还没走完"的阶段。

| 阶段 | 还在这一阶段的证据 | 怎么查 |
|---|---|---|
| 1 定题 | 没有设计文档，或有但没有用户批准的记录 | `docs/designs/` 下除 `archive/`、`reviews/` 外没有 `.md`；会话记录的状态行里没有"已批准" |
| 2 事实核对 | 有已批准的设计文档，没有依赖事实记录 | `grep -rlE '依据类型\|读过源码\|读过示例\|实测过' docs/` 没有结果；或记录里设计依赖的接口有的没有对应条目 |
| 3 评审 | 有事实记录，没有评审记录，或待决事项用户还没答复 | `docs/designs/reviews/` 为空且设计文档里没有评审记录；会话记录"未决问题"里还有 `- [ ]` |
| 4 定稿 | 评审已答复，正文没有合并 | `docs/designs/archive/` 下没有 `*-review-record.md`；或 `grep -nE '取代\|以本条为准\|此前的说法'` 在设计正文里有结果 |
| 5 实现 | 已定稿，代码没写完 | 定稿提交之后 `git log` 里没有改动代码的提交；或项目的测试跑不过；或定稿里的要求有的找不到对应测试 |
| 6 检查 | 测试通过，改动还没审过 | `git diff <默认分支>...HEAD --stat` 有内容，会话记录里没有这批改动的审查结果，或还有未处理的阻塞问题 |
| 7 交付 | 审查通过，还没有合并 | `git status -sb` 显示有未推送的提交；`gh pr list --head <分支>` 为空，或 PR 的状态不是已合并 |
| 8 沉淀 | PR 已合并，这一轮没有沉淀的结论 | 会话记录里既没有写进 RnDStack 的提交号，也没有"本轮无新增" |

- 八个阶段都走完了，就是新一轮，从第 1 阶段开始；项目已有定稿而用户带来的是一批新要求时，走 `rndstack:flow` 的增量改版路线。
- 用户带来的是对某个算法或数字的质疑，不是功能，走 `rndstack:flow` 指向的 `rndstack:doubt-to-experiment`，不套这张表。
- 判断完说出依据："在第几阶段，因为查到了什么、没查到什么"。再按技能树的连招说一句"在哪套连招的第几招，下一招是什么"：各技能末尾的“在技能树里的位置”写着它所在的连招和上下招。下一招是草稿时照草稿做，是灰格（还没写成技能）时照常往下做，都要说明这一步还没有经过实战的技能。

### 4. 接上会话记录

会话记录只在每个阶段结束时更新。上次停在阶段中间时，再用 pstack `recall`（或本机存过的 gstack `/context-restore`）还原做到一半的现场；两者与会话记录对不上的地方，以仓库里的记录为准。

按 `rndstack:session-log`：这件事已有记录就在原文件上接着写，更新状态行；没有就新建一份。把第 2、3 步的结果记进去。

### 5. 宣布阶段，直接进入

用一句话告诉用户"现在是第几阶段，接下来用哪个技能"，然后马上调用 `rndstack:flow` 阶段表里那个阶段对应的技能，不停下来等确认。那个技能不在时，按 `AGENTS.md` 的对照表手工做，并说明是手工做的。

## 规则

- **证据含糊就问，不猜。** 会话记录和仓库证据对不上、设计文档不在约定的位置、有几份设计文档不知道指哪一份、仓库不是 git 仓库或是空的，都属于含糊。把查到的摆出来，问用户一次："看起来在第几阶段或第几阶段，是哪一个？"
- **宁可往前判，不往后判。** 拿不准某个阶段是否走完，按没走完处理。尤其是第 2 阶段：没有事实记录就不进评审，除非设计确实不依赖任何外部接口，这时明说"第 2 阶段无事可核"并记进会话记录。
- **只读着判断。** 第 3 步只读文件和 git 历史，不改任何东西；跑测试之外不执行项目代码。
- **不重复 flow。** 阶段怎么做、交接什么，去读 `rndstack:flow` 和对应的技能，不在这里另写一套。两处说法不一致时以 `rndstack:flow` 为准，并提出来修正这个文件。
- **代价大的阶段先提醒。** 要进入的是第 3 阶段时，先按 `rndstack:flow`"开始之前"里估算代价的那一条说明代价，小改动改用 `/review`。这是进入前唯一要等用户回话的情形。

<!-- skill-links:start（由 scripts/skill-tree.py 生成，不要手改；关系改 scripts/skill-tree.txt） -->
## 在技能树里的位置

分支：主线·流程 · 层：T0 入口 · 主要阶段：入口

- 协同：repo-bootstrap（草稿，见本仓库 drafts/repo-bootstrap/SKILL.md），目录按约定建好，start 才能不问就判断阶段
- 连招“想法到 PR”第 1/13 招：起手；下一招 gstack `/office-hours`
- 连招“离开再回来”第 4/4 招：上一招 `rndstack:cloud-setup`；收招
- 连招“并排出几套方案”第 1/6 招：起手；下一招 `rndstack:assumption-ledger`
- 连招“放手自动做”第 1/6 招：起手；下一招 `rndstack:assumption-ledger`
<!-- skill-links:end -->
