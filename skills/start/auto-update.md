# 自动更新

rndstack 作为 Claude Code 插件安装后，每次会话开始时在后台跑一次 `scripts/auto-update.sh`（由 `hooks/hooks.json` 的 SessionStart 钩子调用，不拖慢开工），一天至多真正执行一次。

## 它做什么

| 对象 | 做法 |
|---|---|
| rndstack | `claude plugin marketplace update rndstack`，再 `claude plugin update rndstack@rndstack` |
| pstack | 同上，市场名 `cursor-plugins`。没装就跳过 |
| gstack | 不替它升级，只把它自带的自动升级打开（`gstack-config set auto_upgrade true`）；之后任何一个 gstack 技能运行时发现新版会自己升。用户明确设成 `false` 的不动 |

- 结果逐行写在 `~/.claude/rndstack/update.log`（只留最近 60 行）。`rndstack:start` 第 2 步读它最后几行，一并报告。
- 更新落在磁盘上，**本次会话仍是旧版**，下次会话或重新加载插件之后才生效。报告里照这样说，不说"已是最新"。
- 桌面版不把 `claude` 命令放进 PATH，脚本会到应用自带的位置去找；都找不到就在日志里写"找不到 claude 命令"，不算失败。

## 开关和手动运行

- 关掉：环境变量 `RNDSTACK_AUTO_UPDATE=0`。
- 立刻跑一次：`sh <插件目录>/scripts/auto-update.sh --force`。
- Claude Code 自己也有按市场的自动更新（设置里该市场的 `autoUpdate`，第三方市场默认关）。两者不冲突：那个只管插件，这个顺带管 gstack。

## 内网模式

存在 `~/.claude/rndstack/offline`（离线安装脚本 `scripts/offline-install.sh` 写的），或设了环境变量 `RNDSTACK_OFFLINE=1` 时，脚本不联网，也不去打开 gstack 的自动升级，只在日志里记一行“内网模式”和离线包日期。`rndstack:start` 读到这一行，就在报告里写“内网模式，离线包是哪天的”，并按 `AGENTS.md` 的“内网或没有外网时”换做法。升级靠新的离线包，见仓库的 `docs/intranet.md`。

## 不适用的地方

- 用 `scripts/install.sh` 装到别的平台的：没有钩子，照 README 在克隆里 `git pull` 后重跑安装脚本。
- 云端会话：环境每次新建，装的就是当时的最新版，见 `rndstack:cloud-setup`。

## 没有验证的

钩子的写法依据 Claude Code 官方文档（插件的 `hooks/hooks.json`、`${CLAUDE_PLUGIN_ROOT}`、`async`）。脚本本身实测过；钩子在会话开始时确实被触发这一点，要等装上这一版、重开一次会话后看日志才算验证。
