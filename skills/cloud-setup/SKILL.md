---
name: cloud-setup
description: 在 Claude Code 云端会话里安装并保持 gstack、pstack、rndstack 可用，以及云端环境特有问题的处理办法：推送被拒、分支显示未推送、合并后的分支怎么继续用。新开云端会话发现技能不在、推送失败、或要给环境配置安装脚本时使用。
---

# 云端环境

云端容器是临时的。每个新会话都从头克隆仓库，装在容器里的东西不会留到下一次。要保留的只有两种办法：推送到仓库，或写进环境的安装脚本。

## 安装脚本

把下面的内容放进云端环境的安装脚本，每个新容器会自动执行。脚本以失败不阻塞会话的方式编写。

```bash
#!/bin/bash
export HOME="${HOME:-/root}"
export PATH="$HOME/.bun/bin:/opt/node22/bin:$PATH"
G="$HOME/.claude/skills/gstack"
B="$HOME/.claude/upstream-backup"
BU=https://github.com/rogerzhuuva/rndstack/releases/download/upstream-backup
if [ ! -d "$G" ]; then
  git clone --single-branch --depth 1 https://github.com/garrytan/gstack.git "$G" \
    || { echo "gstack 原址不可用，改用备份"; rm -rf "$G"; mkdir -p "$(dirname "$G")"; curl -fsSL "$BU/gstack.tar.gz" | tar -xz -C "$(dirname "$G")"; } || true
fi
if [ -d "$G" ]; then
  (cd "$G" && ./setup --no-browser -q --pack ops,dev-tools,release,design </dev/null) || echo "gstack setup failed"
fi
if command -v claude >/dev/null; then
  claude plugin marketplace add cursor/plugins || true
  if ! claude plugin install pstack@cursor-plugins; then
    echo "pstack 原址不可用，改用备份"
    mkdir -p "$B" && curl -fsSL "$BU/pstack.tar.gz" | tar -xz -C "$B" \
      && claude plugin marketplace add "$B/pstack-backup" && claude plugin install pstack@cursor-plugins \
      || echo "pstack install failed"
  fi
  claude plugin marketplace add rogerzhuuva/rndstack || true
  claude plugin install rndstack@rndstack || echo "rndstack install failed"
fi
exit 0
```

- gstack 的 `./setup` 默认只装 `core` 包的十个技能。`--pack ops,dev-tools,release,design` 装上 RnDStack 点名的其余技能（`/eval-plan`、`/codex`、`/build-check` 等，清单见 `scripts/external-skills.txt`）；只想加一个技能、不动已存的包，用 `./setup --add-include <技能名>`。
- gstack、pstack 默认从原址装。原址取不到（仓库删了、改成私有、网络拦了）时，脚本改从 RnDStack 的发布 `upstream-backup` 下载备份包：gstack 解开就是原仓库的文件，照常 `./setup`；pstack 解到 `~/.claude/upstream-backup/pstack-backup`，当本地插件市场添加，插件名和技能名不变。这个目录装好后不能删，插件从这里读。备份每周由 CI 跟上游同步，对应的上游提交和版本见发布里的 `SOURCES.txt`；用的是备份时，告诉用户备份是哪天的哪个版本。备份装的 gstack 不是 git 检出，`/gstack-upgrade` 用不了，原址恢复后删掉 `~/.claude/skills/gstack` 让脚本重新克隆。
- 模型选择等个人配置写在 `~/.claude/rules/` 下，同样要由安装脚本写出，否则下次会话就没了。
- 改了安装脚本之后，在真正的新会话里看一眼技能列表才算验证过。

## 浏览器

gstack 自带的浏览器下载可能被网络策略拦截。安装时加 `--no-browser`，并把环境变量 `GSTACK_CHROMIUM_PATH` 指向容器里预装的 Chromium。外部网站是否可访问取决于环境的网络白名单。

## 常见问题

| 现象 | 原因 | 处理 |
|---|---|---|
| 推送返回 403，提示没有访问权限 | GitHub 应用没有装到该仓库，或账号关联没刷新 | 用户到 GitHub 连接页面重新关联并确认仓库在允许列表里。重试不会有不同结果，不要反复重试 |
| 推送成功，但检查脚本说分支没有推送 | 浅克隆只跟踪默认分支，本地没有新分支的远程引用 | `git config remote.origin.fetch '+refs/heads/*:refs/remotes/origin/*'` 然后 `git fetch origin` |
| PR 合并后要在同一分支上继续工作 | 分支落后于默认分支 | `git fetch origin main` 后 `git merge --ff-only origin/main`，再继续提交 |
| 想在用户账号下新建仓库 | 会话只能操作已挂载的仓库 | 请用户在 GitHub 上新建，再把仓库挂到会话 |
| 技能列表里没有 `/gstack-ship`，或输入不带 `gstack-` 前缀的旧名跑的不是 gstack | gstack 的交付技能改名为 `/gstack-ship`，不带前缀的名字现在是 Claude Code 自带的命令 | 用 `/gstack-ship`；容器里是旧版就 `/gstack-upgrade`，或删掉 `~/.claude/skills/gstack` 让安装脚本重新克隆 |
| gstack 装了但技能调不起来 | 安装不完整 | 运行 `~/.claude/skills/gstack/bin/gstack-doctor`，照它给的修法做 |
| 蓝牙、串口等本机硬件 | 云端容器碰不到用户的设备 | 这部分只能在用户本地运行；云端负责代码、模拟设备上的测试和文档 |

## 规则

- 每完成一段工作就提交并推送，不攒着。
- 不替用户合并 PR，除非用户明确要求。
- 本地电脑上的安装云端改不到，把要运行的命令给用户。
- 从本机把工作交给云端、以及回来后怎样接回，见 `rndstack:handoff`。

<!-- skill-links:start（由 scripts/skill-tree.py 生成，不要手改；关系改 scripts/skill-tree.txt） -->
## 在技能树里的位置

分支：环境与工具 · 层：T2 主动 · 主要阶段：全程

- 前置：`rndstack:handoff`，交来交接说明（推荐先做，没有就在这里补）
- 协同：platform-install（草稿，见本仓库 drafts/platform-install/SKILL.md），一个管别的平台和内网，一个管云端会话
- 协同：`rndstack:handoff`，挪到云端时一个管交接，一个管工具在不在
- 连招“离开再回来”第 3/4 招：上一招 `rndstack:handoff`；下一招 `rndstack:start`
- 正在走连招时：这一招做完，说一句“第几招完成，交出了什么；下一招是什么”，直接进入下一招；下一招要用户拍板、代价大或交付停在 PR 时停下等用户。细则见 `rndstack:start` 同目录的 `combos.md`。
<!-- skill-links:end -->
