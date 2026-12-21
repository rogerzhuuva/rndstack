---
name: platform-install
description: RnD：把 RnDStack 装到 Claude Code 以外的平台（WorkBuddy、CodeBuddy、DeepSeek Harness、Codex、Cursor）或公司内网机器上，并自检装对了没有。用户说"装到某某平台""内网怎么装""技能没出现"时使用。
---

# 多平台和内网安装

> 未经实战：下面的规则取自外部资料，还没在真实项目里用过。照着做，把不合用的地方记进会话记录；用过之后按 rndstack:distill 把出处换成实战里发生的事，用不上的规则删掉，再去掉这一行。

> 和上游的分工：gstack 用自己的 `./setup` 和 gstack-harness 注册到其它平台，pstack 只有 Cursor 和 Claude Code 版，`setup-pstack` 配它的模型。这个技能只管 RnDStack 自己的技能怎样装到各平台，以及装完怎样验证。云端会话用 rndstack:cloud-setup。

## 为什么

各平台的技能目录、命名规则、是否支持插件都不一样，文档也常常落后于实现。装完不验证，就会出现"技能目录里有文件，但平台没加载"或"技能里点名的另一个技能在这个平台叫别的名字"。

## 做法

1. **认平台。** 问清或查出：是哪个平台、哪个版本、技能目录在哪。本仓库 `AGENTS.md` 的"装到别的平台"和 `scripts/install.sh` 开头列了已知的目录；平台文档与之不一致时以平台文档为准，并回来改这两处。
2. **装。** Claude Code 用插件市场装；其它平台运行 `scripts/install.sh <技能目录>`，它会把技能名改成 `rndstack-<名>` 并把互相引用一起改掉。克隆的仓库要留着，技能里引用它的 `AGENTS.md`。
3. **内网或没有外网的机器。** 照 `docs/intranet.md`：在能上网的机器上用 `scripts/offline-bundle.sh` 打离线包，带进内网后运行 `scripts/offline-install.sh`。它会关掉联网的自动更新。
4. **自检。** 逐项确认并把结果报给用户：平台的技能列表里能看到 `rndstack-start`（或 Claude Code 里的 rndstack:start）；数量和仓库里 `skills/` 下的目录数一致；让平台执行一次启动技能，看它能读到技能树概况；随便挑一个带参考文件的技能，确认同目录的参考文件也在。
5. **查依赖。** gstack、pstack 在这个平台上有没有。没有的，技能里点名它们的地方按 `AGENTS.md` 的对照表手工做，并告诉用户哪些步骤是手工替代的。
6. **记下来。** 平台、版本、目录、装的 RnDStack 版本、自检结果、遇到的坑，写进会话记录；目录和做法与仓库里写的不一样的，提出来改仓库。
7. **更新和卸载。** 更新是在克隆里拉取新版（内网是换新的离线包）后重跑安装脚本，它会清掉已改名或删除的旧技能；卸载用 `--uninstall`。

## 规则

- 技能是一个带 SKILL.md 的目录，开头的 name 要和目录名一致，description 决定何时被触发；各平台按这个约定发现技能。（来源：Agent Skills 规范）
- 插件和市场可以从本地目录或内部 git 地址添加，不必经公网。（来源：Claude Code 文档 "Plugin marketplaces"）
- 装完用真实调用验证，不以"文件已复制"为准。（来源：本仓库 rndstack:cloud-setup 的既有约定，非外部资料）

## 来源

以下是外部资料，不是实战出处。引用凭记忆写，网络受限时没有逐条核对原文；有了实战经验后，每条规则要换成或补上一次真实发生的事。

- Agent Skills 规范. https://agentskills.io/specification
- Anthropic. Claude Code 文档：Create and distribute a plugin marketplace. https://docs.anthropic.com/en/docs/claude-code/plugin-marketplaces

<!-- skill-links:start（由 scripts/skill-tree.py 生成，不要手改；关系改 scripts/skill-tree.txt） -->
## 在技能树里的位置

分支：环境与工具 · 层：T2 主动 · 主要阶段：全程

- 协同：`rndstack:cloud-setup`，一个管别的平台和内网，一个管云端会话
- 连招“新环境新项目”第 1/6 招：起手；下一招 `rndstack:repo-bootstrap`
- 正在走连招时：这一招做完，说一句“第几招完成，交出了什么；下一招是什么”，直接进入下一招；下一招要用户拍板、代价大或交付停在 PR 时停下等用户。细则见 `rndstack:start` 同目录的 `combos.md`。
<!-- skill-links:end -->
