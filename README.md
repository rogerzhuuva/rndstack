# RnDStack

从真实项目工作中沉淀下来的开发方法，打包成 Claude Code 插件。

RnDStack 不重复 [gstack](https://github.com/garrytan/gstack) 和 [pstack](https://github.com/cursor/plugins/tree/main/pstack) 已有的能力。它规定的是：按什么顺序用它们，阶段之间交接什么，哪些决定必须由人来做。

这个仓库只收方法，不收任何项目的具体内容。

介绍页：<https://rogerzhuuva.github.io/rndstack/>（源文件是 `docs/index.html`，单个文件，不依赖外部资源）。

## 安装

需要先装好 gstack 和 pstack。gstack 建议带上可选包：`./setup --pack ops,dev-tools,release`。然后在 Claude Code 里依次输入：

```
/plugin marketplace add rogerzhuuva/rndstack
```

```
/plugin install rndstack@rndstack
```

云端会话的自动安装见 `skills/cloud-setup/SKILL.md`。

gstack 或 pstack 的原址万一取不到（仓库删了、改成私有），本仓库的发布 [`upstream-backup`](https://github.com/rogerzhuuva/rndstack/releases/tag/upstream-backup) 里有两者的备份包，每周由 CI 跟上游同步，`SOURCES.txt` 记着对应的上游提交和版本。默认仍从原址装，备份只作后备，用法见 `AGENTS.md` 的"上游备份"。两个上游都是 MIT 许可证，包内保留了原许可证和出处。

## 在其它代理里用（Grok Bot、Cursor、Codex 等）

技能就是 `skills/<名称>/SKILL.md`，不依赖 Claude Code。两种用法：

- 让代理克隆这个仓库，先读根目录的 `AGENTS.md`，它说明了怎么找技能、技能里点名的 gstack 和 pstack 不在时怎么做同样的事。
- 或者把技能装进代理的技能目录：`scripts/install.sh <目标目录>`。

## 技能

装好以后输入 `/rndstack:start`：它显示下面这棵技能树，检查 gstack 和 pstack 是否就绪，判断项目在哪个阶段，然后直接进入该阶段的技能。

<!-- skill-tree:start（由 scripts/skill-tree.py 生成，不要手改；分组改 scripts/skill-tree.txt） -->
当前 **16/66** 个技能（上限 66 个，规则见 `skills/distill/SKILL.md`）。中间一列是阶段或用途，小字是这一阶段用到的 gstack、pstack 技能；右边一列是技能和它的图标。

<img src="docs/skill-tree.svg" width="100%" alt="RnDStack 技能树，16/66 个技能">

<details><summary>文字版（Mermaid）</summary>

```mermaid
flowchart LR
  root(["RnDStack 技能树<br/>16/66"])
  root --> g0["入口<br/>从这里开始"]
  g0 --> s_start(["start"])
  g0 --> s_flow(["flow"])
  root --> g1["1 定题<br/>gstack /office-hours、/spec"]
  root --> g2["2 事实核对<br/>pstack how、why"]
  g2 --> s_evidence_first(["evidence-first"])
  root --> g3["3 评审<br/>gstack /autoplan、/codex"]
  g3 --> s_decision_gate(["decision-gate"])
  root --> g4["4 定稿"]
  g4 --> s_consolidate_spec(["consolidate-spec"])
  root --> g5["5 实现<br/>pstack poteto-mode、tdd、architect、swarm"]
  g5 --> s_delegate_verify(["delegate-verify"])
  root --> g6["6 检查<br/>gstack /review、/qa；pstack interrogate、blast-radius"]
  root --> g7["7 交付<br/>gstack /gstack-ship、/document-release"]
  root --> g8["8 沉淀<br/>pstack reflect；gstack /retro"]
  g8 --> s_distill(["distill"])
  root --> g9["全程<br/>哪个阶段都可能用到；pstack show-me-your-work、recall、ketchup"]
  g9 --> s_session_log(["session-log"])
  g9 --> s_handoff(["handoff"])
  g9 --> s_cloud_setup(["cloud-setup"])
  root --> g10["研究与论文<br/>质疑设计、写报告和论文时"]
  g10 --> s_doubt_to_experiment(["doubt-to-experiment"])
  g10 --> s_verification_gate(["verification-gate"])
  g10 --> s_literature_scan(["literature-scan"])
  g10 --> s_research_doc_review(["research-doc-review"])
  g10 --> s_latex_report(["latex-report"])
  g10 --> s_report_to_paper(["report-to-paper"])
```

</details>

| | 技能 | 归属 | 作用 |
|---|---|---|---|
| <img src="docs/icons/start.svg" width="28" height="28" alt=""> | `/rndstack:start` | 入口 | 一键启动：显示技能树，查前提，判断项目在哪个阶段，接上会话记录，直接进入该阶段的技能 |
| <img src="docs/icons/flow.svg" width="28" height="28" alt=""> | `/rndstack:flow` | 入口 | 总流程：从想法到交付的阶段、每个阶段用哪个工具 |
| <img src="docs/icons/evidence-first.svg" width="28" height="28" alt=""> | `/rndstack:evidence-first` | 2 事实核对 | 设计依赖外部接口时，先读真实代码并标注依据 |
| <img src="docs/icons/decision-gate.svg" width="28" height="28" alt=""> | `/rndstack:decision-gate` | 3 评审 | 哪些事助手自己定，哪些必须用户拍板，怎么一次问清 |
| <img src="docs/icons/consolidate-spec.svg" width="28" height="28" alt=""> | `/rndstack:consolidate-spec` | 4 定稿 | 评审后把设计文档合并成单一正文并存档评审记录 |
| <img src="docs/icons/delegate-verify.svg" width="28" height="28" alt=""> | `/rndstack:delegate-verify` | 5 实现 | 把实现交给子代理时怎样切分、写任务说明和验收 |
| <img src="docs/icons/distill.svg" width="28" height="28" alt=""> | `/rndstack:distill` | 8 沉淀 | 把新的方法经验沉淀进这个仓库 |
| <img src="docs/icons/session-log.svg" width="28" height="28" alt=""> | `/rndstack:session-log` | 全程 | 把讨论和评审过程结构化地记进仓库 |
| <img src="docs/icons/handoff.svg" width="28" height="28" alt=""> | `/rndstack:handoff` | 全程 | 用户离开或挪到云端时怎样交接，怎样攒一张需本人操作的清单 |
| <img src="docs/icons/cloud-setup.svg" width="28" height="28" alt=""> | `/rndstack:cloud-setup` | 全程 | 云端会话里保持工具可用，以及常见问题的处理 |
| <img src="docs/icons/doubt-to-experiment.svg" width="28" height="28" alt=""> | `/rndstack:doubt-to-experiment` | 研究与论文 | 用实验回答对设计的质疑：预先登记、开发集与测试集分开、测试集只跑一次、报告加可调用代码 |
| <img src="docs/icons/verification-gate.svg" width="28" height="28" alt=""> | `/rndstack:verification-gate` | 研究与论文 | 给大模型参与推理的系统加硬性核验：模型只形式化和讲解，程序算结论，过确定性闸门，不过就不下结论；配重放命令和错误注入表 |
| <img src="docs/icons/literature-scan.svg" width="28" height="28" alt=""> | `/rndstack:literature-scan` | 研究与论文 | 改方向或写论文之前做一轮有据可查的文献检索：分路检索、脚本逐条核对、综述与方向分开、“没找到”和“没有”分开写 |
| <img src="docs/icons/research-doc-review.svg" width="28" height="28" alt=""> | `/rndstack:research-doc-review` | 研究与论文 | 评审科研项目文档：论证、验证、跨文件一致性、前期继承、知识产权覆盖 |
| <img src="docs/icons/latex-report.svg" width="28" height="28" alt=""> | `/rndstack:latex-report` | 研究与论文 | 把研究报告排成 LaTeX 并渲染成 PDF：正本仍是 Markdown，转换不改数字，交付前做静态检查 |
| <img src="docs/icons/report-to-paper.svg" width="28" height="28" alt=""> | `/rndstack:report-to-paper` | 研究与论文 | 把已完成的研究报告改写成论文稿：文献先查证再引用，对照原始结果文件审一致性，如实交代 AI 的参与 |
<!-- skill-tree:end -->

技能树由 `scripts/skill-tree.py` 生成，同一棵树也出现在介绍页和 `start` 技能里；上面那张带图标的树图是 `docs/skill-tree.svg`，也由它生成。增删或改名技能、调整分组之后运行它；`scripts/skill-tree.py --check` 在三处有任何一处过期、或技能数超过 66 时失败，CI 会跑这一条。分组只在 `scripts/skill-tree.txt` 里改。每个技能的线条图标在 `docs/icons/<名称>.svg`，脚本把它画进树图、内联进介绍页（技能区和流程图里写着 `data-skill` 的图标位）、在上表引用；缺图标或不合画法（见 `docs/icons/README.md`）时 `--check` 失败。

## 与 gstack、pstack 的关系

```
  想法 ──> gstack /office-hours ──> rndstack:evidence-first ──> gstack /autoplan
                                                                    │
                                                    rndstack:decision-gate（用户拍板）
                                                                    │
  交付 <── gstack /gstack-ship <── gstack /review、/qa <── pstack 实现 <── rndstack:consolidate-spec

  全程：rndstack:session-log        结束后：rndstack:distill
```

上面是每个阶段必走的那一个。此外各技能在具体的步骤里点名了更多 gstack、pstack 技能，按情况加用：

| 阶段 | gstack | pstack |
|---|---|---|
| 1 定题 | `/spec` | |
| 2 事实核对 | `/digital-twin` | `how`、`why` |
| 3 评审 | `/plan-ceo-review`、`/plan-eng-review`、`/codex` | `interrogate` |
| 5 实现 | `/build-check`、`/freeze` | `swarm`、`arena` |
| 6 检查 | `/qa-only` | `interrogate`、`blast-radius` |
| 7 交付 | `/document-release`、`/land-and-deploy`、`/canary` | |
| 8 沉淀 | `/retro`、`/learn`、`/write-skill` | `reflect`、`correct` |
| 全程 | `/context-save`、`/context-restore` | `show-me-your-work`、`recall`、`ketchup` |
| 研究与论文 | `/eval-plan`、`/make-pdf` | `figure-it-out`、`technical-writing`、`unslop` |

什么情况下用哪一个，见 `skills/flow/SKILL.md` 的"按情况加用"表。gstack 默认只装 `core` 包的十个技能，表里其余的要 `~/.claude/skills/gstack/setup --pack ops,dev-tools,release`。

RnDStack 点名的每个外部技能登记在 `scripts/external-skills.txt`。`scripts/external-skills.py` 查正文、登记表、`AGENTS.md` 的手工做法三处是否一致，CI 在推送时跑；加 `--upstream` 再对着 gstack、pstack 的仓库查名字和包有没有变，CI 每周跑一次，上游改名时会报出来。

## 许可

MIT
