---
name: repro-package
description: RnD：复现包。要把结果交给别人、投稿或结题之前，打一个能一键重跑的包：锁定环境、准备数据、重跑脚本、和报告里的数字比对。用户说"让别人能复现""打包代码和数据"时使用。
---

# 复现包

> 未经实战：下面的规则取自外部资料，还没在真实项目里用过。照着做，把不合用的地方记进会话记录；用过之后按 rndstack:distill 把出处换成实战里发生的事，用不上的规则删掉，再去掉这一行。

## 为什么

"代码已开源"不等于能复现：缺依赖版本、缺数据下载步骤、缺跑哪个脚本出哪张图。复现包的标准是一个没参与过的人照着 README 能得到同样的数字。

## 做法

1. **锁环境。** 依赖写死版本（锁文件或容器镜像），写明操作系统、硬件要求和大致运行时间。
2. **备数据。** 能附带的附带；不能附带的写清下载地址、校验值和预处理脚本（数据卡见 data-provenance）。
3. **一个入口。** 一个命令从原始数据跑到报告里的每张表和图；跑全量太久时，另给一个几分钟能跑完的小规模版本。
4. **对表。** 写一张表：报告里的每个数字 → 由哪个脚本、哪个结果文件产生；重跑后自动比对，写明允许的误差。
5. **找人试。** 在一台干净的机器上，让没参与过的人照 README 跑一遍，记下卡住的地方并修好。

## 规则

- 复现包至少包含：说明文件、依赖清单、数据获取方式、生成每个结果的脚本。（来源：ACM 制品评审与徽章 1.1 的"可用""可复现"标准）
- 把产生结果的完整流程脚本化，不留手工步骤。（来源：Sandve 等 2013 规则 1、2）
- 提供原始数据和中间结果的获取方式，以及每张图背后的数据。（来源：Sandve 等 2013 规则 5、7）
- 写明计算资源和运行时间。（来源：Pineau 等 2021 的复现清单）

## 来源

以下是外部资料，不是实战出处。有了实战经验后，每条规则要换成或补上一次真实发生的事。

- ACM (2020). Artifact Review and Badging, Version 1.1. https://www.acm.org/publications/policies/artifact-review-and-badging-current
- Sandve G. K. et al. (2013). Ten Simple Rules for Reproducible Computational Research. *PLOS Computational Biology* 9(10). https://doi.org/10.1371/journal.pcbi.1003285
- Pineau J. et al. (2021). Improving Reproducibility in Machine Learning Research. *JMLR* 22(164). https://jmlr.org/papers/v22/20-303.html

<!-- skill-links:start（由 scripts/skill-tree.py 生成，不要手改；关系改 scripts/skill-tree.txt） -->
## 在技能树里的位置

分支：研究方法 · 层：T3 进阶 · 主要阶段：7 交付

- 前置：`rndstack:experiment-log`，交来实验记录（必须先有）
- 前置：`rndstack:data-provenance`，交来数据卡（必须先有）
- 连招“一轮实验到可复现”第 7/7 招：上一招 `rndstack:negative-result`；收招
- 正在走连招时：这一招做完，说一句“第几招完成，交出了什么；下一招是什么”，直接进入下一招；下一招要用户拍板、代价大或交付停在 PR 时停下等用户。细则见 `rndstack:start` 同目录的 `combos.md`。
<!-- skill-links:end -->
