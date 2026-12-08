---
name: start
description: 一键启动 RnDStack：显示技能树，查 gstack、pstack 是否就绪，判断项目在哪个阶段、在哪套连招的第几招，接上会话记录，直接进入该做的技能。用户说"一键启动""开始工作""接着上次做""走某某连招"，或输入 /rndstack:start（可带连招名）时使用。只想了解流程用 rndstack:flow。
---

# 一键启动

## 为什么

`rndstack:flow` 讲清了有哪些阶段，但每次开工仍要自己做四件事：确认工具在、想起上次停在哪、找到会话记录、挑对技能。这四件事每次都一样，漏掉任何一件，后面都要返工：工具不在会做到一半才发现，阶段判断错会跳过事实核对，记录没接上会丢掉之前的决定。这个技能把它们按固定顺序做完，然后直接开始干活。

阶段的定义、每个阶段用哪个技能、进入下一阶段的条件，都以 `rndstack:flow` 为准，这里不重复。

## 做法

按顺序做，前一步没做完不做后一步。

### 1. 显示技能树

把下面这棵树原样输出给用户，包括第一行的技能数。

<!-- skill-tree:start（由 scripts/skill-tree.py 生成，不要手改；分组改 scripts/skill-tree.txt） -->
```text
RnDStack 技能树  16/66（另有草稿 12 个、灰格 32 个）
├─ 入口：start、flow
├─ 主线·流程（从想法到交付的骨架，各阶段由人把关的那一步；草稿 2，灰格 4）
│  ├─ T1 evidence-first
│  └─ T2 consolidate-spec
├─ 协作与决策（谁来定、人不在时怎么办、假设和变更怎么管；灰格 4）
│  ├─ T1 decision-gate
│  └─ T2 handoff
├─ 代理编排（把活交给子代理时怎样切分、并行、验收、止损；灰格 4）
│  └─ T2 delegate-verify
├─ 研究方法（质疑设计、做实验、对结论负责；草稿 6，灰格 3）
│  ├─ T2 literature-scan
│  ├─ T2 doubt-to-experiment
│  └─ T2 verification-gate
├─ 写作与发表（把结果写成报告和论文，投出去再改回来；草稿 2，灰格 4）
│  ├─ T3 report-to-paper
│  └─ T3 latex-report
├─ 科研项目（立项、中期、结题、成果；灰格 8）
│  └─ T2 research-doc-review
├─ 沉淀与记忆（把经验写成规则，让规则保持新鲜；草稿 1，灰格 3）
│  ├─ T1 session-log
│  └─ T3 distill
└─ 环境与工具（安装、云端、平台和仓库约定；草稿 1，灰格 2）
   └─ T2 cloud-setup
```

连招（`/rndstack:start <标识或名称>` 一句话启动，做法见下面“按连招启动”；带“草稿”的招式照 `drafts/<名>/SKILL.md` 做并说明是草稿，带“灰格”的还没写，照 `scripts/skill-tree.txt` 里它的一句话说明手工做）：

- **想法到 PR**（`mainline`），新功能、新项目：start → /office-hours → evidence-first → /autoplan → decision-gate → consolidate-spec → pstack poteto-mode → delegate-verify → /review → review-triage（灰格） → release-gate（草稿） → /gstack-ship → distill
- **离开再回来**（`relay`），用户要离开、电脑会离线、挪到云端：session-log → handoff → cloud-setup → start
- **用实验回答质疑**（`doubt`），有人质疑算法、阈值、数字：doubt-to-experiment → baseline-first（灰格） → experiment-log（草稿） → stats-check（草稿） → verification-gate → decision-gate
- **报告到投稿**（`paper`），研究做完要发表：literature-scan → report-writing（灰格） → report-to-paper → research-doc-review → latex-report → submission-check（草稿） → rebuttal（草稿）
- **立项到验收**（`project`），申报或承接科研项目：research-question（灰格） → proposal-draft（灰格） → metric-plan（灰格） → progress-report（灰格） → milestone-review（灰格） → test-report（灰格） → acceptance-pack（灰格）
- **定稿后的新要求**（`revise`），已有定稿，用户又提一批要求：change-request（灰格） → review-panel（灰格） → decision-gate → consolidate-spec
- **出错到规则**（`incident`），故障、实验翻车、返工：root-cause（草稿） → incident-review（灰格） → distill → skill-audit（灰格）
<!-- skill-tree:end -->

括号里是这一阶段用到的 gstack、pstack 技能。这棵树由 `scripts/skill-tree.py` 生成，不手改。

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
- gstack 装了但技能调不起来，先跑 `~/.claude/skills/gstack/bin/gstack-doctor`，它逐项给出修法。

### 3. 判断项目在哪个阶段

用户点名了一套连招时（例如 `/rndstack:start paper`、"走报告到投稿这套连招"），不按下表判断，改按下面“按连招启动”一节做。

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

## 按连招启动

连招是第 1 步技能树下面列的那几套：每套是一串固定顺序的技能，前一招交出的产物是后一招的前置。用户一句话就能启动一套，之后一招接一招往下走。

1. **认出是哪一套。** 用户说了连招名（“报告到投稿”）、标识（`paper`，可以跟在 `/rndstack:start` 后面），或描述的情况正好是某一套的起手条件。对不上，或者有两套都像，把连招列表摆出来问一次，不猜。
2. **第 1、2 步照做**：显示技能树，检查前提。
3. **定从第几招开始。** 默认从第一招开始。仓库里已经有前面几招的产物时（每个技能末尾“在技能树里的位置”的“前置”一行写着要什么产物），从第一招往后查，停在第一个产物还没有的那一招。拿不准就往前判，和第 3 步一样只读不改。用户说“从头开始”就从第一招开始。第一招是 `start` 本身的（想法到 PR），这一招就是现在这一步，从第二招算起。
4. **第 4 步照做**，会话记录的状态行里写上“连招：<名称>，第 i/n 招”。
5. **宣布并进入。** 一句话说清“走<名称>，共 n 招，从第 i 招 <技能> 开始，之后依次是……”，然后直接进入那一招，不等确认。招式是 gstack、pstack 的技能就调用它，不在时按 `AGENTS.md` 的对照表手工做；是灰格（还没写成技能），就按它的一句话说明手工做（说明在本仓库 `scripts/skill-tree.txt` 的 `slot` 行，README 的灰格清单里也有），并说明这一步没有现成的技能。是草稿，就读 rndstack 的 `drafts/<名>/SKILL.md` 照做（插件目录或本仓库里有；都找不到就读 https://github.com/rogerzhuuva/rndstack/blob/main/drafts/<名>/SKILL.md），开头说一句“这一招是草稿，规则来自外部资料、还没经过实战”，做完把不合用的地方记进会话记录，留给 `rndstack:distill` 转正时用。
6. **一招做完，提示并进入下一招。** 每个技能末尾“在技能树里的位置”写着这套连招的下一招。说一句“第 i 招完成，交出了<产物>；下一招是<技能>”，然后直接进入。遇到下面几种情况停下来等用户，并把“连招：<名称>，第几招”记进会话记录，下次 `start` 从这里接上：
   - 下一招要用户拍板（`rndstack:decision-gate` 的关口）；
   - 下一招代价大（例如 `/autoplan`，按下面“代价大的阶段先提醒”）；
   - 交付停在 PR，等用户合并；
   - 用户说先停。
7. **收招。** 最后一招做完，说“<名称>走完”，列出这一路交出的产物。这套连招里没有 `rndstack:distill` 的，问一句要不要沉淀这一轮的经验。

## 规则

- **证据含糊就问，不猜。** 会话记录和仓库证据对不上、设计文档不在约定的位置、有几份设计文档不知道指哪一份、仓库不是 git 仓库或是空的，都属于含糊。把查到的摆出来，问用户一次："看起来在第几阶段或第几阶段，是哪一个？"
- **宁可往前判，不往后判。** 拿不准某个阶段是否走完，按没走完处理。尤其是第 2 阶段：没有事实记录就不进评审，除非设计确实不依赖任何外部接口，这时明说"第 2 阶段无事可核"并记进会话记录。
- **只读着判断。** 第 3 步只读文件和 git 历史，不改任何东西；跑测试之外不执行项目代码。
- **不重复 flow。** 阶段怎么做、交接什么，去读 `rndstack:flow` 和对应的技能，不在这里另写一套。两处说法不一致时以 `rndstack:flow` 为准，并提出来修正这个文件。
- **代价大的阶段先提醒。** 要进入的是第 3 阶段时，先按 `rndstack:flow`"开始之前"里估算代价的那一条说明代价，小改动改用 `/review`。这是进入前唯一要等用户回话的情形。

<!-- skill-links:start（由 scripts/skill-tree.py 生成，不要手改；关系改 scripts/skill-tree.txt） -->
## 在技能树里的位置

分支：主线·流程 · 层：T0 入口 · 主要阶段：入口

- 连招“想法到 PR”第 1/13 招：起手；下一招 gstack `/office-hours`
- 连招“离开再回来”第 4/4 招：上一招 `rndstack:cloud-setup`；收招
<!-- skill-links:end -->
