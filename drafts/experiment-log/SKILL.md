---
name: experiment-log
description: 实验记录。每次跑实验、仿真或测量时，记下配置、种子、代码和数据版本、结果和一句结论，失败的也记。用户说"记一下这次运行""上次那个结果怎么跑出来的"时使用。
---

# 实验记录

> 草稿：未经实战。下面的规则取自外部资料，还没在真实项目里用过。照着做，并把不合用的地方记进会话记录；用过之后按 rndstack:distill 转正。

> 和上游的分工：gstack 的 /eval-plan 管跑之前的预先登记（门槛、对照、停止规则），pstack 的 show-me-your-work 管决定的流水。这份草稿只管每次运行之后的记录：配置、种子、数据版本、结果，失败也记。

## 为什么

跑出一个好结果，往往说不出是哪一版代码、哪组参数。失败的运行不记，下一个人会再跑一遍同样的失败。记录要在运行时写，事后补的只会补成功的那些。

## 做法

1. **一个追加式的记录文件**（如 `experiments/log.md` 或每次一个目录），只追加不改写。
2. **每次运行一条**，包含：时间、目的（想回答什么）、代码提交号、数据版本、完整配置或配置文件路径、随机种子、运行命令、结果文件路径、一句结论。
3. **结果和图由脚本从结果文件生成**，记录里只引用文件，不手抄数字。
4. **失败、中断、结果不好的运行也记**，写明怎么失败的。
5. **改了结论就追加更正**，不改旧条目。

## 规则

- 每个结果都记下产生它的过程，包括所有手工步骤。（来源：Sandve 等 2013 规则 1、2）
- 记录所用程序的确切版本。（来源：Sandve 等 2013 规则 3）
- 含随机性的分析记下随机种子。（来源：Sandve 等 2013 规则 6）
- 报告超参数的搜索范围和试过的次数，不只报最终选中的那组。（来源：Pineau 等 2021 的复现清单）

## 来源

以下是外部资料，不是实战出处。转正时每条规则要换成或补上一次真实发生的事。

- Sandve G. K., Nekrutenko A., Taylor J., Hovig E. (2013). Ten Simple Rules for Reproducible Computational Research. *PLOS Computational Biology* 9(10). https://doi.org/10.1371/journal.pcbi.1003285
- Pineau J. et al. (2021). Improving Reproducibility in Machine Learning Research. *JMLR* 22(164). https://jmlr.org/papers/v22/20-303.html

<!-- skill-links:start（由 scripts/skill-tree.py 生成，不要手改；关系改 scripts/skill-tree.txt） -->
## 在技能树里的位置

分支：研究方法 · 层：T1 被动 · 主要阶段：全程 · 状态：草稿（未经实战，不随插件安装）

- 后续：stats-check（草稿，见本仓库 drafts/stats-check/SKILL.md），交给它实验记录
- 后续：negative-result（草稿，见本仓库 drafts/negative-result/SKILL.md），交给它实验记录
- 后续：repro-package（草稿，见本仓库 drafts/repro-package/SKILL.md），交给它实验记录
- 后续：report-writing（草稿，见本仓库 drafts/report-writing/SKILL.md），交给它实验记录
- 连招“用实验回答质疑”第 3/6 招：上一招 baseline-first（草稿，见本仓库 drafts/baseline-first/SKILL.md）；下一招 stats-check（草稿，见本仓库 drafts/stats-check/SKILL.md）
- 正在走连招时：这一招做完，说一句“第几招完成，交出了什么；下一招是什么”，直接进入下一招；下一招要用户拍板、代价大或交付停在 PR 时停下等用户。细则见 `rndstack:start` 同目录的 `combos.md`。
<!-- skill-links:end -->
