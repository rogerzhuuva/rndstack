---
name: repo-bootstrap
description: RnD：新项目按约定建好目录和起始文件（设计、评审、会话记录、数据、脚本、结果各放哪），让 start 能判断阶段、别人能看懂。用户说"新建一个项目""初始化仓库"，或 start 报"找不到约定的位置"时使用。
---

# 新项目起步

> 未经实战：下面的规则取自外部资料，还没在真实项目里用过。照着做，把不合用的地方记进会话记录；用过之后按 rndstack:distill 把出处换成实战里发生的事，用不上的规则删掉，再去掉这一行。

> 和上游的分工：上游没有按 RnDStack 约定建目录的技能。约定本身分散在 rndstack:start（按哪些位置判断阶段）、rndstack:session-log（会话记录放哪）和 rndstack:consolidate-spec（定稿和归档放哪）里，这个技能只是把它们一次建好，不另立约定；说法不一致时以那三个技能为准。

## 为什么

rndstack:start 靠固定位置的文件判断项目在哪个阶段。目录不按约定，它每次都要问用户；研究项目里原始数据、处理后的数据、结果、手改过的图混在一起，三个月后没人说得清哪个数是哪来的。

## 做法

1. **先看现状。** 是空目录、已有代码的仓库，还是别的约定下的项目？已有内容的不搬动，只补缺的目录，并把不一致之处告诉用户。
2. **初始化仓库。** 不是 git 仓库就初始化；加 `.gitignore`（依赖目录、构建产物、大数据文件、密钥文件）；有秘密风险的照`rndstack:secrets-hygiene` 加提交前扫描。
3. **建文档目录。** `docs/designs/`（设计文档，下设 `reviews/` 和 `archive/`）、`docs/office-hours/` 等会话记录目录（按 rndstack:session-log 的命名）。
4. **研究项目另建。** `data/raw/`（原始数据，只读不改）、`data/processed/`（由脚本生成）、`scripts/` 或 `src/`、`results/`（脚本输出的数和图，不手改）、`reports/`。数据不进 git 的，在 `data/README.md` 里写怎么取、校验值是多少（`rndstack:data-provenance`）。
5. **写 README。** 项目是什么、怎样安装和运行、目录各放什么、当前状态。一屏以内。
6. **写项目说明文件。** 构建、测试、检查命令和本项目特有的禁忌，照`rndstack:project-memory` 的写法，只写必要的。
7. **记环境。** 依赖写进锁定文件，记下语言和工具版本，保证换一台机器能装起来。
8. **第一次提交，然后启动。** 提交后运行 rndstack:start，确认它判断为第 1 阶段且没有报"位置含糊"。

## 规则

- 原始数据保持不动，处理后的数据和结果由脚本从它生成，各放各的目录。（来源：Wilson 等 2017 "Good enough practices in scientific computing"）
- 项目用统一的、别人一看就懂的目录结构，分析可以从原始数据一路重跑出来。（来源：DrivenData 的 Cookiecutter Data Science）
- 每个项目根目录放 README，说明项目和各目录的用途。（来源：Wilson 等 2017）

## 来源

以下是外部资料，不是实战出处。引用凭记忆写，网络受限时没有逐条核对原文；有了实战经验后，每条规则要换成或补上一次真实发生的事。

- Wilson G. et al. (2017). Good enough practices in scientific computing. *PLOS Computational Biology* 13(6). https://doi.org/10.1371/journal.pcbi.1005510
- DrivenData. Cookiecutter Data Science. https://cookiecutter-data-science.drivendata.org/

<!-- skill-links:start（由 scripts/skill-tree.py 生成，不要手改；关系改 scripts/skill-tree.txt） -->
## 在技能树里的位置

分支：环境与工具 · 层：T2 主动 · 主要阶段：1 定题

- 协同：`rndstack:start`，目录按约定建好，start 才能不问就判断阶段
- 连招“新环境新项目”第 2/6 招：上一招 `rndstack:platform-install`；下一招 `rndstack:secrets-hygiene`
- 正在走连招时：这一招做完，说一句“第几招完成，交出了什么；下一招是什么”，直接进入下一招；下一招要用户拍板、代价大或交付停在 PR 时停下等用户。细则见 `rndstack:start` 同目录的 `combos.md`。
<!-- skill-links:end -->
