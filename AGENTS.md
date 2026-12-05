# 给代理看的入口

这个仓库是一组开发方法技能。你不是 Claude Code 也能用：每个技能是 `skills/<名称>/SKILL.md` 一个文件，开头的 `description` 写了它做什么、什么时候该用。

## 怎么用

1. 先读 `skills/flow/SKILL.md`。它说明一件事从提出到交付分哪些阶段、每个阶段用哪个技能。要直接开工，照 `skills/start/SKILL.md` 做：它查前提、判断项目在哪个阶段、进入该阶段的技能。
2. 用户的请求对上某个技能的 `description` 时，把那个 `SKILL.md` 整篇读完再动手，照"做法"和"规则"执行。
3. 技能里写 `rndstack:<名称>` 的地方，指的就是 `skills/<名称>/SKILL.md`。

## 技能里提到的其它工具不在时

技能会点名 gstack 和 pstack 的技能。你的环境里没有它们时，不要跳过那一步，按下表做同样的事，并在给用户的总结里写明"这一步没有用某某工具，是按说明手工做的"。

| 技能里写的 | 没有时怎么做 |
|---|---|
| gstack `/office-hours` | 先问清要解决的问题、给谁用、不做什么，写成一页设计文档请用户批准 |
| gstack `/autoplan`、`/plan-eng-review` | 从范围、界面、工程三个角度各审一遍设计，每条意见写成可照做的规定，改变用户已定方向的留给用户决定 |
| gstack `/eval-plan` | 实验前写下指标、门槛、参与比较的方案、对照、停止规则 |
| gstack `/review`、`/qa` | 逐行读改动找错；把程序跑起来按用户的用法走一遍 |
| gstack `/ship` | 跑通测试，提交，推送，开合并请求 |
| pstack `poteto-mode`、`tdd` | 先写会失败的测试，再写实现，结论附运行输出 |
| pstack `arena` | 同一问题让几条路线各做一版，用同一批数据比 |
| pstack `interrogate` | 另起一个只读的审查者专门找错，每条发现附可重跑的命令 |

## 不变的几条

- 改变用户已定方向的建议不自动采纳，交给用户定。
- 没有核实过的说法标"未核实"。
- 秘密、内部地址、客户信息不进这个仓库。
- 往这个仓库加新经验按 `skills/distill/SKILL.md`。技能总数上限 66 个；增删或改名技能后运行 `scripts/skill-tree.py`，提交前 `scripts/skill-tree.py --check` 要通过。

## 装进本机技能目录

`scripts/install.sh <目标目录>` 把全部技能复制过去，目录名加 `rndstack-` 前缀。例如装进一个项目供 Cursor 系的代理读取：`scripts/install.sh <项目>/.cursor/skills`。
