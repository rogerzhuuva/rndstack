# 草稿

这里是按外部资料先写好的技能草稿，对应 `scripts/skill-tree.txt` 里的 `draft` 行，在技能树里显示为半亮格子。现在 42 个规划过的位置都有草稿，没有空着的灰格。

- **不安装。** 插件只加载 `skills/`，`scripts/install.sh` 也只复制 `skills/`，所以草稿不会出现在技能列表里。连招走到草稿这一步时，`rndstack:start` 会让助手读这里的文件照做。
- **规则都标了外部来源，但没有实战出处。** 用的时候照做，把不合用的地方记进会话记录。
- **转正**按 `skills/distill/SKILL.md`：每条规则换成或补上一次真实发生的事，用不上的删掉；移到 `skills/<名>/`，删掉"草稿：未经实战"那行和来源一节的提示语，画图标，把 `draft` 改成 `skill`，运行 `scripts/skill-tree.py`。

## 和 gstack、pstack 的分工

2026-12-09 按上游备份（gstack 1.109.0.0、pstack 0.15.51）逐个核对过头 12 个草稿；2026-12-21 把剩下的 30 个灰格也写成了草稿，写之前按上游备份（gstack 1.111.5.0、pstack 0.15.51）的技能清单和描述核对过。和上游技能部分重叠的，都在草稿开头写了“和上游的分工”，只补上游没写的部分。

| 草稿 | 上游相近的技能 | 草稿只管什么 |
|---|---|---|
| root-cause | pstack principle-fix-root-causes、tdd | 复现、缩小、二分的排障步骤 |
| decision-record | pstack show-me-your-work、why | 值得单独成文的决定和否决的方案 |
| experiment-log | gstack /eval-plan、pstack show-me-your-work | 每次运行之后的记录 |
| stats-check | pstack benchmark-checklist | 统计推断，不管性能测量 |
| negative-result | gstack /eval-plan 的停止规则 | 停下之后怎样写负结果 |
| release-gate | gstack /gstack-ship、/land-and-deploy、/canary | 合并前由人把关的证据、未做事项、回滚 |
| scope-guard | gstack /freeze、pstack principle-subtract-before-you-add | 实现中发现的新活怎样记账、交回关口 |
| spike | pstack how、why | 读代码答不了、要动手试的问题：限时、只交结论 |
| review-triage | gstack /review、/codex，pstack interrogate | 拿到多份发现之后的合并、分级、分派 |
| glossary | pstack principle-model-the-domain | 开工时把文档、代码、任务说明的叫法定下来 |
| model-routing | pstack setup-pstack，gstack /codex、benchmark-models | 哪类活配哪档模型、何时必须换模型验证 |
| review-panel | gstack /autoplan | 角度要自己定、评审者要互相独立时 |
| long-run-guard | gstack runaway-stopper | 开跑之前把检查点、预算、止损条件写死 |
| merge-arbiter | pstack swarm、arena | 每份单看都通过、放在一起矛盾时怎样裁决 |
| research-question | gstack /office-hours，pstack sharpen、reframe | 研究课题的可检验问题、假设和边界 |
| baseline-first | gstack /eval-plan、pstack benchmark-checklist | 对照组是什么、是否被公平对待 |
| field-test | gstack /qa、digital-twin | 人在现场做的实物测试：计划、记录、差距分析 |
| report-writing | pstack technical-writing、principle-explain-the-number | 结论分级、措辞的把握程度和证据对齐 |
| slides-from-report | gstack /make-pdf | 幻灯和报告的对应关系 |
| incident-review | gstack /retro、pstack reflect | 单次事故的经过和原因，产出交 distill |
| project-memory | gstack /learn、/context-save，pstack recall | 每次都读进来的说明文件里放什么、何时清理 |
| skill-audit | gstack /write-skill、pstack reflect | 按用量把技能减下来 |
| platform-install | gstack 的 setup 和 gstack-harness、pstack setup-pstack | rndstack 自己装到各平台和内网，以及装完的自检 |

其余 19 个上游没有同类：leakage-check、data-provenance、repro-package、submission-check、rebuttal、secrets-hygiene、cost-estimate、change-request、risk-register、bilingual-sync、repo-bootstrap，以及科研项目分支的 8 个（prior-work-ledger、proposal-draft、metric-plan、progress-report、test-report、ip-disclosure、milestone-review、acceptance-pack）。

## 这批草稿的限度

- 2026-12-21 写的 30 个草稿，外部资料的引用是凭记忆写的，当时的网络只放行了少数站点，没能逐条打开原文核对。用到某条规则之前，先核对它引的资料。
- 科研项目分支的 8 个只写了通用做法。各单位、各计划的模板和管理办法不同，用的时候以用户给的指南、任务书原文为准。
- ip-disclosure 只帮发明人把技术讲清楚，不代替专利代理师，也不是法律意见。

转正或新写技能之前都要先查一遍上游有没有同类，做法见 `skills/distill/SKILL.md` 第 3 步。
