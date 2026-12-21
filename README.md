# RnDStack

从真实项目工作中沉淀下来的开发方法。每个技能是一个 `SKILL.md` 文件（Agent Skills 格式），可以作为 Claude Code 插件安装，也能装进 WorkBuddy、DeepSeek Harness、Codex、Cursor 等读 `SKILL.md` 的智能体平台。

RnDStack 不重复 [gstack](https://github.com/garrytan/gstack) 和 [pstack](https://github.com/cursor/plugins/tree/main/pstack) 已有的能力。它规定的是：按什么顺序用它们，阶段之间交接什么，哪些决定必须由人来做。

这个仓库只收方法，不收任何项目的具体内容。

介绍页：<https://rogerzhuuva.github.io/rndstack/>（源文件是 `docs/index.html`，单个文件，不依赖外部资源）。

## 安装

RnDStack 架在 gstack 和 pstack 之上，三者对各平台的支持不一样：

| | Claude Code | WorkBuddy、DeepSeek Harness 等其它平台 |
|---|---|---|
| RnDStack | 插件，见下 | 复制进平台的技能目录，见下 |
| gstack | 原生支持 | Codex 原生支持；另有十来个实验性平台。不在列表里的平台用它的 `gstack-harness register generic` 注册（见 [gstack docs/hosts.md](https://github.com/garrytan/gstack/blob/main/docs/hosts.md)） |
| pstack | 原生支持（Cursor 也是） | 没有对应版本 |

gstack、pstack 不在时，技能照样能用：`AGENTS.md` 的对照表写了每个被点名的外部技能该怎么手工做，代理会在总结里写明哪一步是手工做的。

### Claude Code

先装好 gstack 和 pstack。gstack 建议带上可选包：`./setup --pack ops,dev-tools,release,design`。然后在 Claude Code 里依次输入：

```
/plugin marketplace add rogerzhuuva/rndstack
```

```
/plugin install rndstack@rndstack
```

云端会话的自动安装见 `skills/cloud-setup/SKILL.md`。

### WorkBuddy、DeepSeek Harness 和其它平台

最省事的办法是把下面这句话连同仓库地址发给平台里的代理：

```
安装这个仓库的技能：https://github.com/rogerzhuuva/rndstack ，照仓库根目录 AGENTS.md 的"装到别的平台"一节做。
```

只贴一个 GitHub 地址也可能装上（WorkBuddy 的代理会自己去读仓库），但这个仓库有 <!-- skill-count -->61<!-- /skill-count --> 个技能，放在 `skills/` 下面一层，代理不一定知道要逐个注册、该放哪个目录；带上这句话，它就照固定的步骤做。

自己动手装：

```sh
git clone https://github.com/rogerzhuuva/rndstack.git ~/rndstack
sh ~/rndstack/scripts/install.sh <技能目录>
```

| 平台 | 技能目录 |
|---|---|
| WorkBuddy | `~/.workbuddy/skills`（官方文档没写本地目录，这个取自社区教程；也可以在"专家·技能·连接器"里上传单个技能的压缩包） |
| CodeBuddy Code | `~/.codebuddy/skills`（也可以试插件市场：`/plugin marketplace add rogerzhuuva/rndstack`，仓库里放了它要的 `.codebuddy-plugin/marketplace.json`，未实测） |
| DeepSeek Harness | `~/.agents/skills` 或 `~/.dsh/skills` |
| Codex | `~/.agents/skills` |
| Cursor | `<项目>/.cursor/skills` |

安装脚本把每个技能复制成 `rndstack-<名称>`（比如 `rndstack-start`），并把技能之间的互相指称改成这个名字；克隆要留着，技能里引用的 `AGENTS.md` 在那里。更新：在克隆里 `git pull` 后重跑一次脚本，改了名或删掉的技能会顺带从技能目录里清掉（装过哪些记在技能目录的 `.rndstack-installed` 里）。卸载：`sh ~/rndstack/scripts/install.sh --uninstall <技能目录>`。

Claude Code 插件版会自动更新：会话开始时在后台更新 rndstack 和 pstack，并打开 gstack 自带的自动升级，一天至多一次，说明见 `skills/start/auto-update.md`，关掉用 `RNDSTACK_AUTO_UPDATE=0`。

更新会整目录替换清单里的技能，请先备份自己改过的文件。遇到清单外的同名目录或同名符号链接，脚本会在改动前停止。确认内容并移走冲突项后再重试。

在这些平台上要知道的几点：

- 入口是 `rndstack-start`；能用斜杠命令的平台输入 `/rndstack-start`（CodeBuddy Code、DeepSeek Harness 的文档写明支持），不能的就直接说"用 rndstack-start 开始"。下文和技能里写的 `/rndstack:<名称>` 是 Claude Code 插件的叫法。
- `cloud-setup` 只适用于 Claude Code 的云端会话，别的平台用不上。
- 技能里的 `~/.claude/...` 路径、`claude plugin ...` 命令是 Claude Code 上的做法，`start` 检查前提时会按平台换成等效做法；pstack 在别的平台上记为"不适用"，不算缺项。
- 以上平台的安装方法都是读官方文档或源码说明写的，没有在 WorkBuddy、DeepSeek Harness 上实际装过；装不上请开 issue。

### 公司内网

内网机器访问不了 GitHub 时，在能上网的机器上运行 `sh scripts/offline-bundle.sh --gstack-deps <输出目录>` 打一个离线包，带进内网解开后运行 `sh rndstack-offline/install.sh`。它装上 rndstack、pstack、gstack 三者并关掉联网的自动更新，全程不访问网络。内网有代码托管时也可以改用内部 git 镜像。步骤、限制和验证到什么程度见 [docs/intranet.md](docs/intranet.md)；哪些做法在内网要换一种，见 `AGENTS.md` 的“内网或没有外网时”。

### 上游备份

gstack 或 pstack 的原址万一取不到（仓库删了、改成私有），本仓库的发布 [`upstream-backup`](https://github.com/rogerzhuuva/rndstack/releases/tag/upstream-backup) 里有两者的备份包，每周由 CI 跟上游同步，`SOURCES.txt` 记着对应的上游提交和版本。默认仍从原址装，备份只作后备，用法见 `AGENTS.md` 的"上游备份"。两个上游都是 MIT 许可证，包内保留了原许可证和出处。

## 技能

装好以后输入 `/rndstack:start`（其它平台是 `/rndstack-start`）：它显示下面这棵技能树，检查 gstack 和 pstack 是否就绪，判断项目在哪个阶段、在哪套连招的第几招，然后直接进入该阶段的技能。要直接走某一套连招，在后面加上它的标识，比如 `/rndstack:start paper`（连招列表见下）。

<!-- skill-tree:start（由 scripts/skill-tree.py 生成，不要手改；分组改 scripts/skill-tree.txt） -->
当前 **61/66** 个技能，另有 0 个草稿和 0 个灰格。灰格是规划好、还没写的技能；草稿是照外部资料先写好的一版，放在 `drafts/`，不随插件安装，等真实项目里用过、有了出处再转正（规则见 `skills/distill/SKILL.md`）。每一行是一个分支，每一列是一层：T1 被动（各阶段常驻）、T2 主动（要一个阶段产物）、T3 进阶（要前一招的产物）。虚线圈是灰格，半亮的是草稿。

<img src="docs/skill-tree.svg" width="100%" alt="RnDStack 技能树，61/66 个技能，0 个灰格">

<details><summary>文字版（Mermaid，粗箭头是硬前置）</summary>

```mermaid
flowchart LR
  root(["RnDStack 技能树<br/>61/66"])
  root --> b_main["主线·流程"]
  b_main --> s_start(["T0 start"])
  b_main --> s_flow(["T0 flow"])
  b_main --> s_evidence_first(["T1 evidence-first"])
  b_main --> s_scope_guard(["T1 scope-guard"])
  b_main --> s_cost_estimate(["T1 cost-estimate"])
  b_main --> s_spike(["T2 spike"])
  b_main --> s_consolidate_spec(["T2 consolidate-spec"])
  b_main --> s_root_cause(["T2 root-cause"])
  b_main --> s_review_triage(["T2 review-triage"])
  b_main --> s_release_gate(["T3 release-gate"])
  root --> b_collab["协作与决策"]
  b_collab --> s_decision_gate(["T1 decision-gate"])
  b_collab --> s_assumption_ledger(["T1 assumption-ledger"])
  b_collab --> s_progress_card(["T1 progress-card"])
  b_collab --> s_glossary(["T1 glossary"])
  b_collab --> s_handoff(["T2 handoff"])
  b_collab --> s_change_request(["T2 change-request"])
  b_collab --> s_risk_register(["T2 risk-register"])
  root --> b_agents["代理编排"]
  b_agents --> s_model_routing(["T1 model-routing"])
  b_agents --> s_delegate_verify(["T2 delegate-verify"])
  b_agents --> s_review_panel(["T2 review-panel"])
  b_agents --> s_long_run_guard(["T2 long-run-guard"])
  b_agents --> s_merge_arbiter(["T3 merge-arbiter"])
  root --> b_research["研究方法"]
  b_research --> s_experiment_log(["T1 experiment-log"])
  b_research --> s_data_provenance(["T1 data-provenance"])
  b_research --> s_research_question(["T2 research-question"])
  b_research --> s_literature_scan(["T2 literature-scan"])
  b_research --> s_baseline_first(["T2 baseline-first"])
  b_research --> s_doubt_to_experiment(["T2 doubt-to-experiment"])
  b_research --> s_verification_gate(["T2 verification-gate"])
  b_research --> s_stats_check(["T2 stats-check"])
  b_research --> s_leakage_check(["T2 leakage-check"])
  b_research --> s_field_test(["T2 field-test"])
  b_research --> s_negative_result(["T3 negative-result"])
  b_research --> s_repro_package(["T3 repro-package"])
  root --> b_writing["写作与发表"]
  b_writing --> s_figure_from_script(["T1 figure-from-script"])
  b_writing --> s_report_writing(["T2 report-writing"])
  b_writing --> s_bilingual_sync(["T2 bilingual-sync"])
  b_writing --> s_report_to_paper(["T3 report-to-paper"])
  b_writing --> s_latex_report(["T3 latex-report"])
  b_writing --> s_slides_from_report(["T3 slides-from-report"])
  b_writing --> s_submission_check(["T3 submission-check"])
  b_writing --> s_rebuttal(["T3 rebuttal"])
  root --> b_project["科研项目"]
  b_project --> s_prior_work_ledger(["T1 prior-work-ledger"])
  b_project --> s_proposal_draft(["T2 proposal-draft"])
  b_project --> s_metric_plan(["T2 metric-plan"])
  b_project --> s_research_doc_review(["T2 research-doc-review"])
  b_project --> s_progress_report(["T2 progress-report"])
  b_project --> s_test_report(["T2 test-report"])
  b_project --> s_ip_disclosure(["T2 ip-disclosure"])
  b_project --> s_milestone_review(["T3 milestone-review"])
  b_project --> s_acceptance_pack(["T3 acceptance-pack"])
  root --> b_memory["沉淀与记忆"]
  b_memory --> s_session_log(["T1 session-log"])
  b_memory --> s_decision_record(["T1 decision-record"])
  b_memory --> s_incident_review(["T2 incident-review"])
  b_memory --> s_project_memory(["T2 project-memory"])
  b_memory --> s_distill(["T3 distill"])
  b_memory --> s_skill_audit(["T3 skill-audit"])
  root --> b_env["环境与工具"]
  b_env --> s_secrets_hygiene(["T1 secrets-hygiene"])
  b_env --> s_cloud_setup(["T2 cloud-setup"])
  b_env --> s_platform_install(["T2 platform-install"])
  b_env --> s_repo_bootstrap(["T2 repo-bootstrap"])
  s_evidence_first --> s_decision_gate
  s_decision_gate ==> s_consolidate_spec
  s_consolidate_spec --> s_delegate_verify
  s_session_log --> s_handoff
  s_handoff --> s_cloud_setup
  s_doubt_to_experiment --> s_verification_gate
  s_evidence_first --> s_research_doc_review
  s_literature_scan --> s_report_to_paper
  s_doubt_to_experiment --> s_report_to_paper
  s_report_to_paper --> s_latex_report
  s_session_log --> s_distill
  s_review_triage --> s_release_gate
  s_delegate_verify ==> s_merge_arbiter
  s_research_question --> s_baseline_first
  s_experiment_log ==> s_stats_check
  s_data_provenance ==> s_leakage_check
  s_experiment_log ==> s_negative_result
  s_experiment_log ==> s_repro_package
  s_data_provenance ==> s_repro_package
  s_experiment_log --> s_report_writing
  s_report_writing ==> s_slides_from_report
  s_report_to_paper ==> s_submission_check
  s_submission_check ==> s_rebuttal
  s_proposal_draft --> s_metric_plan
  s_metric_plan ==> s_progress_report
  s_metric_plan ==> s_test_report
  s_progress_report ==> s_milestone_review
  s_test_report ==> s_acceptance_pack
  s_root_cause --> s_incident_review
  s_session_log ==> s_skill_audit
  s_consolidate_spec ==> s_change_request
  s_assumption_ledger --> s_delegate_verify
  s_cost_estimate --> s_long_run_guard
  s_research_question --> s_proposal_draft
  s_prior_work_ledger --> s_proposal_draft
  s_glossary --> s_bilingual_sync
  s_field_test --> s_test_report
  s_review_panel --> s_review_triage
  s_prior_work_ledger --> s_ip_disclosure
  classDef slot stroke-dasharray: 4 3,color:#8a887f
  classDef draft stroke-dasharray: 4 3,fill:#f3e3d9
```

</details>

| | 技能 | 分支 | 层 | 主要阶段 | 作用 |
|---|---|---|---|---|---|
| <img src="docs/icons/start.svg" width="28" height="28" alt=""> | `/rndstack:start` | 主线·流程 | T0 入口 | 入口 | 一键启动：报技能树概况，查前提，判断项目在哪个阶段，接上会话记录，直接进入该阶段的技能 |
| <img src="docs/icons/flow.svg" width="28" height="28" alt=""> | `/rndstack:flow` | 主线·流程 | T0 入口 | 入口 | 总流程：从想法到交付的阶段、每个阶段用哪个工具 |
| <img src="docs/icons/evidence-first.svg" width="28" height="28" alt=""> | `/rndstack:evidence-first` | 主线·流程 | T1 被动 | 2 事实核对 | 设计依赖外部接口时，先读真实代码并标注依据 |
| <img src="docs/icons/scope-guard.svg" width="28" height="28" alt=""> | `/rndstack:scope-guard` | 主线·流程 | T1 被动 | 5 实现 | 实现中发现范围在长时，停下来记账并留给关口 |
| <img src="docs/icons/cost-estimate.svg" width="28" height="28" alt=""> | `/rndstack:cost-estimate` | 主线·流程 | T1 被动 | 全程 | 重操作前估时间和用量，定止损点 |
| <img src="docs/icons/spike.svg" width="28" height="28" alt=""> | `/rndstack:spike` | 主线·流程 | T2 主动 | 2 事实核对 | 限时预研：只回答一个问题，交结论不交代码 |
| <img src="docs/icons/consolidate-spec.svg" width="28" height="28" alt=""> | `/rndstack:consolidate-spec` | 主线·流程 | T2 主动 | 4 定稿 | 评审后把设计文档合并成单一正文并存档评审记录 |
| <img src="docs/icons/root-cause.svg" width="28" height="28" alt=""> | `/rndstack:root-cause` | 主线·流程 | T2 主动 | 5 实现 | 排障：复现、缩小、二分、找到根因再修 |
| <img src="docs/icons/review-triage.svg" width="28" height="28" alt=""> | `/rndstack:review-triage` | 主线·流程 | T2 主动 | 6 检查 | 多个审查来源的发现去重、分级、定谁修 |
| <img src="docs/icons/release-gate.svg" width="28" height="28" alt=""> | `/rndstack:release-gate` | 主线·流程 | T3 进阶 | 7 交付 | 交付前的人工关口：写明验证证据、没做的事、回滚办法 |
| <img src="docs/icons/decision-gate.svg" width="28" height="28" alt=""> | `/rndstack:decision-gate` | 协作与决策 | T1 被动 | 3 评审 | 哪些事助手自己定，哪些必须用户拍板，怎么一次问清 |
| <img src="docs/icons/assumption-ledger.svg" width="28" height="28" alt=""> | `/rndstack:assumption-ledger` | 协作与决策 | T1 被动 | 全程 | 把要问用户的事改成带默认值的假设，登记错了重做什么、何时复核 |
| <img src="docs/icons/progress-card.svg" width="28" height="28" alt=""> | `/rndstack:progress-card` | 协作与决策 | T1 被动 | 全程 | 长任务到阶段节点时弹一张带图的进展卡片：做到哪、长什么样、下一步 |
| <img src="docs/icons/glossary.svg" width="28" height="28" alt=""> | `/rndstack:glossary` | 协作与决策 | T1 被动 | 全程 | 术语表：多份文件、多个代理用同一套叫法 |
| <img src="docs/icons/handoff.svg" width="28" height="28" alt=""> | `/rndstack:handoff` | 协作与决策 | T2 主动 | 全程 | 用户离开或挪到云端时怎样交接，怎样攒一张需本人操作的清单 |
| <img src="docs/icons/change-request.svg" width="28" height="28" alt=""> | `/rndstack:change-request` | 协作与决策 | T2 主动 | 3 评审 | 定稿后中途改需求：评估影响，判断退回哪个阶段 |
| <img src="docs/icons/risk-register.svg" width="28" height="28" alt=""> | `/rndstack:risk-register` | 协作与决策 | T2 主动 | 3 评审 | 风险登记，写明触发条件和应对 |
| <img src="docs/icons/model-routing.svg" width="28" height="28" alt=""> | `/rndstack:model-routing` | 代理编排 | T1 被动 | 全程 | 什么活用什么模型，什么时候要换模型交叉验证 |
| <img src="docs/icons/delegate-verify.svg" width="28" height="28" alt=""> | `/rndstack:delegate-verify` | 代理编排 | T2 主动 | 5 实现 | 把实现交给子代理时怎样切分、写任务说明和验收 |
| <img src="docs/icons/review-panel.svg" width="28" height="28" alt=""> | `/rndstack:review-panel` | 代理编排 | T2 主动 | 3 评审 | 按角度并行评审、各存一份、主持方裁决 |
| <img src="docs/icons/long-run-guard.svg" width="28" height="28" alt=""> | `/rndstack:long-run-guard` | 代理编排 | T2 主动 | 全程 | 无人值守的长时间运行：检查点、预算上限、止损条件 |
| <img src="docs/icons/merge-arbiter.svg" width="28" height="28" alt=""> | `/rndstack:merge-arbiter` | 代理编排 | T3 进阶 | 5 实现 | 并行产出在内容上冲突时怎样裁决和合并 |
| <img src="docs/icons/experiment-log.svg" width="28" height="28" alt=""> | `/rndstack:experiment-log` | 研究方法 | T1 被动 | 全程 | 每次运行记配置、种子、数据版本、结果和结论，失败也记 |
| <img src="docs/icons/data-provenance.svg" width="28" height="28" alt=""> | `/rndstack:data-provenance` | 研究方法 | T1 被动 | 全程 | 数据来源、版本、划分和处理步骤写成数据卡 |
| <img src="docs/icons/research-question.svg" width="28" height="28" alt=""> | `/rndstack:research-question` | 研究方法 | T2 主动 | 1 定题 | 把模糊课题收敛成可检验的问题和假设树，写明不研究什么 |
| <img src="docs/icons/literature-scan.svg" width="28" height="28" alt=""> | `/rndstack:literature-scan` | 研究方法 | T2 主动 | 1 定题 | 改方向或写论文之前做一轮有据可查的文献检索：分路检索、脚本逐条核对、综述与方向分开、“没找到”和“没有”分开写 |
| <img src="docs/icons/baseline-first.svg" width="28" height="28" alt=""> | `/rndstack:baseline-first` | 研究方法 | T2 主动 | 3 评审 | 先立最简单的基线和对照，再谈改进 |
| <img src="docs/icons/doubt-to-experiment.svg" width="28" height="28" alt=""> | `/rndstack:doubt-to-experiment` | 研究方法 | T2 主动 | 3 评审 | 用实验回答对设计的质疑：预先登记、开发集与测试集分开、测试集只跑一次、报告加可调用代码 |
| <img src="docs/icons/verification-gate.svg" width="28" height="28" alt=""> | `/rndstack:verification-gate` | 研究方法 | T2 主动 | 5 实现 | 给大模型参与推理的系统加硬性核验：模型只形式化和讲解，程序算结论，过确定性闸门，不过就不下结论；配重放命令和错误注入表 |
| <img src="docs/icons/stats-check.svg" width="28" height="28" alt=""> | `/rndstack:stats-check` | 研究方法 | T2 主动 | 6 检查 | 样本量、置信区间、多重比较、效应量的核对 |
| <img src="docs/icons/leakage-check.svg" width="28" height="28" alt=""> | `/rndstack:leakage-check` | 研究方法 | T2 主动 | 6 检查 | 评测集泄漏、数据污染、训练测试重叠的排查 |
| <img src="docs/icons/field-test.svg" width="28" height="28" alt=""> | `/rndstack:field-test` | 研究方法 | T2 主动 | 6 检查 | 实物或现场测试的计划、记录，以及仿真与实测的差距 |
| <img src="docs/icons/negative-result.svg" width="28" height="28" alt=""> | `/rndstack:negative-result` | 研究方法 | T3 进阶 | 8 沉淀 | 负结果如实记录，按预先写好的停止规则收手 |
| <img src="docs/icons/repro-package.svg" width="28" height="28" alt=""> | `/rndstack:repro-package` | 研究方法 | T3 进阶 | 7 交付 | 复现包：环境锁定、一键重跑、结果比对 |
| <img src="docs/icons/figure-from-script.svg" width="28" height="28" alt=""> | `/rndstack:figure-from-script` | 写作与发表 | T1 被动 | 全程 | 成品里的数字、图表和代码输出由脚本生成后填入，两套实现写对账测试 |
| <img src="docs/icons/report-writing.svg" width="28" height="28" alt=""> | `/rndstack:report-writing` | 写作与发表 | T2 主动 | 7 交付 | 研究报告的写法：结论分级、限定语、证据链 |
| <img src="docs/icons/bilingual-sync.svg" width="28" height="28" alt=""> | `/rndstack:bilingual-sync` | 写作与发表 | T2 主动 | 7 交付 | 中英两版对照维护，不改数字和限定语 |
| <img src="docs/icons/report-to-paper.svg" width="28" height="28" alt=""> | `/rndstack:report-to-paper` | 写作与发表 | T3 进阶 | 7 交付 | 把已完成的研究报告改写成论文稿：文献先查证再引用，对照原始结果文件审一致性，如实交代 AI 的参与 |
| <img src="docs/icons/latex-report.svg" width="28" height="28" alt=""> | `/rndstack:latex-report` | 写作与发表 | T3 进阶 | 7 交付 | 把研究报告排成 LaTeX 并渲染成 PDF：正本仍是 Markdown，转换不改数字，交付前做静态检查 |
| <img src="docs/icons/slides-from-report.svg" width="28" height="28" alt=""> | `/rndstack:slides-from-report` | 写作与发表 | T3 进阶 | 7 交付 | 汇报或答辩幻灯，每个数字指回报告 |
| <img src="docs/icons/submission-check.svg" width="28" height="28" alt=""> | `/rndstack:submission-check` | 写作与发表 | T3 进阶 | 7 交付 | 投稿前检查：格式、声明、AI 参与披露、补充材料 |
| <img src="docs/icons/rebuttal.svg" width="28" height="28" alt=""> | `/rndstack:rebuttal` | 写作与发表 | T3 进阶 | 7 交付 | 审稿意见逐条回复，改稿位置一一对应 |
| <img src="docs/icons/prior-work-ledger.svg" width="28" height="28" alt=""> | `/rndstack:prior-work-ledger` | 科研项目 | T1 被动 | 全程 | 前期成果台账：哪些是继承的、出处在哪 |
| <img src="docs/icons/proposal-draft.svg" width="28" height="28" alt=""> | `/rndstack:proposal-draft` | 科研项目 | T2 主动 | 1 定题 | 申报书、立项书：指标可测，技术路线、进度、预算互相对得上 |
| <img src="docs/icons/metric-plan.svg" width="28" height="28" alt=""> | `/rndstack:metric-plan` | 科研项目 | T2 主动 | 1 定题 | 考核指标、测试方法、证据文件的对照表，立项时就定 |
| <img src="docs/icons/research-doc-review.svg" width="28" height="28" alt=""> | `/rndstack:research-doc-review` | 科研项目 | T2 主动 | 3 评审 | 评审科研项目文档：论证、验证、跨文件一致性、前期继承、知识产权覆盖 |
| <img src="docs/icons/progress-report.svg" width="28" height="28" alt=""> | `/rndstack:progress-report` | 科研项目 | T2 主动 | 6 检查 | 阶段报告：先写完成度和证据，再写计划 |
| <img src="docs/icons/test-report.svg" width="28" height="28" alt=""> | `/rndstack:test-report` | 科研项目 | T2 主动 | 6 检查 | 第三方能照着复测的测试报告 |
| <img src="docs/icons/ip-disclosure.svg" width="28" height="28" alt=""> | `/rndstack:ip-disclosure` | 科研项目 | T2 主动 | 4 定稿 | 专利交底书、软著材料：从创新点出发写保护范围 |
| <img src="docs/icons/milestone-review.svg" width="28" height="28" alt=""> | `/rndstack:milestone-review` | 科研项目 | T3 进阶 | 6 检查 | 中期检查：逐条对指标和证据，提前暴露缺口 |
| <img src="docs/icons/acceptance-pack.svg" width="28" height="28" alt=""> | `/rndstack:acceptance-pack` | 科研项目 | T3 进阶 | 7 交付 | 结题验收材料包，跨文件一致性核对 |
| <img src="docs/icons/session-log.svg" width="28" height="28" alt=""> | `/rndstack:session-log` | 沉淀与记忆 | T1 被动 | 全程 | 把讨论和评审过程结构化地记进仓库 |
| <img src="docs/icons/decision-record.svg" width="28" height="28" alt=""> | `/rndstack:decision-record` | 沉淀与记忆 | T1 被动 | 全程 | 决策记录：为什么这样定、否决了什么 |
| <img src="docs/icons/incident-review.svg" width="28" height="28" alt=""> | `/rndstack:incident-review` | 沉淀与记忆 | T2 主动 | 8 沉淀 | 事故复盘，产出交给 distill |
| <img src="docs/icons/project-memory.svg" width="28" height="28" alt=""> | `/rndstack:project-memory` | 沉淀与记忆 | T2 主动 | 全程 | 长期记忆和项目说明文件写什么、何时清理 |
| <img src="docs/icons/distill.svg" width="28" height="28" alt=""> | `/rndstack:distill` | 沉淀与记忆 | T3 进阶 | 8 沉淀 | 把新的方法经验沉淀进这个仓库 |
| <img src="docs/icons/skill-audit.svg" width="28" height="28" alt=""> | `/rndstack:skill-audit` | 沉淀与记忆 | T3 进阶 | 8 沉淀 | 按会话记录统计技能用量，落实“半年没用就删” |
| <img src="docs/icons/secrets-hygiene.svg" width="28" height="28" alt=""> | `/rndstack:secrets-hygiene` | 环境与工具 | T1 被动 | 全程 | 秘密和内部地址不进仓库：提交前扫描，泄漏后怎么办 |
| <img src="docs/icons/cloud-setup.svg" width="28" height="28" alt=""> | `/rndstack:cloud-setup` | 环境与工具 | T2 主动 | 全程 | 云端会话里保持工具可用，以及常见问题的处理 |
| <img src="docs/icons/platform-install.svg" width="28" height="28" alt=""> | `/rndstack:platform-install` | 环境与工具 | T2 主动 | 全程 | 在 WorkBuddy、DeepSeek Harness 等平台上安装并自检 |
| <img src="docs/icons/repo-bootstrap.svg" width="28" height="28" alt=""> | `/rndstack:repo-bootstrap` | 环境与工具 | T2 主动 | 1 定题 | 新项目按约定建目录，让 start 能判断阶段 |

### 连招

一串有固定顺序的技能，前一招交出的产物是后一招的前置。缺了某一招的产物，就回到交出它的那一招。一句话启动：`/rndstack:start <标识>`（其它平台 `/rndstack-start <标识>`），或者说“走<连招名>这套连招”；之后每招做完会提示并进入下一招，要你拍板、代价大或停在 PR 时停下等你。“就绪”数的是有现成技能的招数（gstack、pstack 的也算）；一半或更多是灰格的标“未就绪”，起手前 start 会先说明再问你。

| 连招 | 标识 | 什么时候起手 | 就绪 | 招式 |
|---|---|---|---|---|
| 想法到 PR | `mainline` | 新功能、新项目 | 16/16 | `start` → gstack `/office-hours` → `evidence-first` → `spike` → gstack `/autoplan` → `risk-register` → `decision-gate` → `consolidate-spec` → pstack `poteto-mode` → `scope-guard` → `delegate-verify` → gstack `/review` → `review-triage` → `release-gate` → gstack `/gstack-ship` → `distill` |
| 离开再回来 | `relay` | 用户要离开、电脑会离线、挪到云端 | 4/4 | `session-log` → `handoff` → `cloud-setup` → `start` |
| 用实验回答质疑 | `doubt` | 有人质疑算法、阈值、数字 | 6/6 | `doubt-to-experiment` → `baseline-first` → `experiment-log` → `stats-check` → `verification-gate` → `decision-gate` |
| 报告到投稿 | `paper` | 研究做完要发表 | 9/9 | `literature-scan` → `report-writing` → `figure-from-script` → `report-to-paper` → `bilingual-sync` → `research-doc-review` → `latex-report` → `submission-check` → `rebuttal` |
| 立项到验收 | `project` | 申报或承接科研项目 | 10/10 | `research-question` → `prior-work-ledger` → `proposal-draft` → `metric-plan` → `progress-report` → `milestone-review` → `field-test` → `test-report` → `ip-disclosure` → `acceptance-pack` |
| 定稿后的新要求 | `revise` | 已有定稿，用户又提一批要求 | 5/5 | `change-request` → `review-panel` → `decision-gate` → `decision-record` → `consolidate-spec` |
| 出错到规则 | `incident` | 故障、实验翻车、返工 | 4/4 | `root-cause` → `incident-review` → `distill` → `skill-audit` |
| 并排出几套方案 | `options` | 用户要几套完整方案并排比较，或要求少做选择、自动执行 | 6/6 | `start` → `assumption-ledger` → `evidence-first` → `delegate-verify` → `decision-gate` → `consolidate-spec` |
| 放手自动做 | `autopilot` | 用户说全部自动执行、不用问，一次要连续做很多步 | 10/10 | `start` → `assumption-ledger` → `cost-estimate` → `long-run-guard` → `model-routing` → `delegate-verify` → `merge-arbiter` → `progress-card` → `session-log` → `distill` |
| 一轮实验到可复现 | `experiment` | 要跑实验出结论，结果之后要给别人复现 | 7/7 | `data-provenance` → `baseline-first` → `experiment-log` → `leakage-check` → `stats-check` → `negative-result` → `repro-package` |
| 报告到汇报 | `brief` | 研究做完要汇报、答辩，或要出另一种语言的版本 | 4/4 | `report-writing` → `figure-from-script` → `slides-from-report` → `bilingual-sync` |
| 新环境新项目 | `bootstrap` | 换了平台或机器（含公司内网），或新建一个项目 | 6/6 | `platform-install` → `repo-bootstrap` → `secrets-hygiene` → `glossary` → `project-memory` → `start` |

### 按阶段看

| 阶段 | 用到的 gstack、pstack | 主要在这一阶段的技能 |
|---|---|---|
| 1 定题 | gstack /office-hours、/spec | `research-question`、`literature-scan`、`proposal-draft`、`metric-plan`、`repo-bootstrap` |
| 2 事实核对 | pstack how、why | `evidence-first`、`spike` |
| 3 评审 | gstack /autoplan、/codex | `decision-gate`、`change-request`、`risk-register`、`review-panel`、`baseline-first`、`doubt-to-experiment`、`research-doc-review` |
| 4 定稿 |  | `consolidate-spec`、`ip-disclosure` |
| 5 实现 | pstack poteto-mode、tdd、architect、swarm | `scope-guard`、`root-cause`、`delegate-verify`、`merge-arbiter`、`verification-gate` |
| 6 检查 | gstack /review、/qa；pstack interrogate、blast-radius | `review-triage`、`stats-check`、`leakage-check`、`field-test`、`progress-report`、`test-report`、`milestone-review` |
| 7 交付 | gstack /gstack-ship、/document-release | `release-gate`、`repro-package`、`report-writing`、`bilingual-sync`、`report-to-paper`、`latex-report`、`slides-from-report`、`submission-check`、`rebuttal`、`acceptance-pack` |
| 8 沉淀 | pstack reflect；gstack /retro | `negative-result`、`incident-review`、`distill`、`skill-audit` |
| 全程 | pstack show-me-your-work、recall、ketchup | `cost-estimate`、`assumption-ledger`、`progress-card`、`glossary`、`handoff`、`model-routing`、`long-run-guard`、`experiment-log`、`data-provenance`、`figure-from-script`、`prior-work-ledger`、`session-log`、`decision-record`、`project-memory`、`secrets-hygiene`、`cloud-setup`、`platform-install` |

<details><summary>0 个草稿</summary>

| 草稿 | 分支 | 层 | 主要阶段 | 做什么 |
|---|---|---|---|---|

</details>


<details><summary>0 个灰格</summary>

| 灰格 | 分支 | 层 | 主要阶段 | 打算做什么 |
|---|---|---|---|---|

</details>
<!-- skill-tree:end -->

技能树由 `scripts/skill-tree.py` 生成，数据只在 `scripts/skill-tree.txt` 里改：每个技能属于哪个分支、哪一层、主要在哪个阶段，技能之间的前置（`needs`）、连招（`combo`）、协同（`synergy`），以及还没写的灰格（`slot`）。同一棵树出现在这里、介绍页和 `start` 技能里，树图是 `docs/skill-tree.svg`；每个技能末尾的“在技能树里的位置”、上面几处写的技能数、介绍页顶栏的版本号也由它生成。`scripts/skill-tree.py --check` 在这些地方有一处过期时失败，CI 会跑这一条；它同时查：技能加灰格不超过 66 个，前置不成环、前置的层不高于后一个，每个技能都在某套连招里，正文里的 `rndstack:<名称>` 都指向现有技能，description 不超过 200 字。每个技能的线条图标在 `docs/icons/<名称>.svg`，脚本把它画进树图、内联进介绍页（技能区和流程图里写着 `data-skill` 的图标位）、在上表引用；缺图标或不合画法（见 `docs/icons/README.md`）时 `--check` 失败。灰格不需要图标，点亮时再画。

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
