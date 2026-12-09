# 草稿

这里是按外部资料先写好的技能草稿，对应 `scripts/skill-tree.txt` 里的 `draft` 行，在技能树里显示为半亮格子。

- **不安装。** 插件只加载 `skills/`，`scripts/install.sh` 也只复制 `skills/`，所以草稿不会出现在技能列表里。连招走到草稿这一步时，`rndstack:start` 会让助手读这里的文件照做。
- **规则都标了外部来源，但没有实战出处。** 用的时候照做，把不合用的地方记进会话记录。
- **转正**按 `skills/distill/SKILL.md`：每条规则换成或补上一次真实发生的事，用不上的删掉；移到 `skills/<名>/`，删掉"草稿：未经实战"那行和来源一节的提示语，画图标，把 `draft` 改成 `skill`，运行 `scripts/skill-tree.py`。

## 和 gstack、pstack 的分工

2026-12-09 按上游备份（gstack 1.109.0.0、pstack 0.15.51）逐个核对过 12 个草稿：有 6 个和上游技能部分重叠，都在草稿开头写了“和上游的分工”，只补上游没写的部分；另外 6 个（leakage-check、data-provenance、repro-package、submission-check、rebuttal、secrets-hygiene）上游没有同类。

| 草稿 | 上游相近的技能 | 草稿只管什么 |
|---|---|---|
| root-cause | pstack principle-fix-root-causes、tdd | 复现、缩小、二分的排障步骤 |
| decision-record | pstack show-me-your-work、why | 值得单独成文的决定和否决的方案 |
| experiment-log | gstack /eval-plan、pstack show-me-your-work | 每次运行之后的记录 |
| stats-check | pstack benchmark-checklist | 统计推断，不管性能测量 |
| negative-result | gstack /eval-plan 的停止规则 | 停下之后怎样写负结果 |
| release-gate | gstack /gstack-ship、/land-and-deploy、/canary | 合并前由人把关的证据、未做事项、回滚 |

转正或新写技能之前都要先查一遍上游有没有同类，做法见 `skills/distill/SKILL.md` 第 3 步。
