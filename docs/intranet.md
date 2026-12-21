# 部署到公司内网

内网机器通常访问不了 GitHub、npm 和外部网站。RnDStack 的技能本身只是文字，不联网也能用；要处理的是三件事：怎样把它和 gstack、pstack 装进去，怎样不让它们去连外网，哪些做法在内网要换一种。

本页讲前两件。第三件的对照表在仓库根目录 `AGENTS.md` 的“内网或没有外网时”，代理干活时读的是那一份。

## 先确认模型能用

RnDStack 不管模型从哪里来，这是平台自己的事，装之前先确认平台在内网里能对话：

- **Claude Code**：经公司代理出网的，设 `HTTPS_PROXY` 和（有自签证书时）`NODE_EXTRA_CA_CERTS`；走公司的模型网关或云厂商的，设 `ANTHROPIC_BASE_URL` 或对应云厂商的开关。要放行哪些域名、各变量怎么设，以 Claude Code 文档的 [Network configuration](https://code.claude.com/docs/en/network-config) 和 [LLM gateway](https://code.claude.com/docs/en/llm-gateway) 为准。想关掉非必要的外发流量，设 `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1`。
- **WorkBuddy、DeepSeek Harness 等**：用平台自己的内网部署办法接上内部模型。

内网里往往只接了一家模型。这时技能里“换一个模型交叉验证”的步骤改成另开一个不带上下文的会话独立重做，或用程序核验，并在结论里说明没有做跨模型验证。

## 办法一：离线包（完全没有外网）

**1. 在能上网的机器上打包。** 克隆本仓库后运行：

```sh
sh scripts/offline-bundle.sh --gstack-deps ~/rndstack-bundle
```

得到 `rndstack-offline-<日期>.tar.gz` 和它的 `.sha256`。包里有 rndstack、pstack、gstack 三者和安装脚本。

- `--gstack-deps` 把 gstack 的依赖和本机的 bun 一起装进包里（包大约 400 MB）。依赖里有按平台编译的文件，所以**打包的机器要和内网机器同一种系统和处理器架构**。内网有 npm 镜像和 bun 的，不加这个选项，包只有二十多兆。
- 不需要 gstack 就加 `--no-gstack`。没有 gstack 时技能照样能用，点名 gstack 的步骤按 `AGENTS.md` 的对照表手工做。
- gstack、pstack 默认取本仓库发布里每周更新的备份包；想用自己手上的版本，用 `--gstack <目录或 tar.gz>`、`--pstack <目录或 tar.gz>`。

**2. 带进内网，核对校验值。** 按公司的规定把两个文件带进去（有的公司要先过安全扫描），然后 `sha256sum -c rndstack-offline-<日期>.tar.gz.sha256`。

**3. 解开并安装。**

```sh
tar -xzf rndstack-offline-<日期>.tar.gz
sh rndstack-offline/install.sh
```

它全程不访问网络，做这几件事：

| 对象 | 做法 |
|---|---|
| rndstack、pstack | 复制到 `~/.claude/rndstack-offline/`，当成本地插件市场加进 Claude Code 并安装。这个目录装好后不能删，插件从这里读 |
| gstack | 放到 `~/.claude/skills/gstack`，运行它的 `./setup --no-browser`；原来有的挪到旁边的 `gstack.before-offline` |
| 联网的更新 | 写下内网标记 `~/.claude/rndstack/offline`，rndstack 的自动更新从此只记一行、不联网；gstack 的自动升级、更新检查、遥测都关掉 |

- 还要装到别的平台：加 `--skills-dir <技能目录>`（可写多次），目录见 `scripts/install.sh` 开头。只装别的平台、不动 Claude Code：再加 `--no-claude`。
- 脚本最后会逐条报告装上了什么、没装上的该怎么手工做。gstack 没装上不影响 rndstack 和 pstack。
- 包里带了 bun 时它被放到 `~/.bun/bin/bun`，要把 `~/.bun/bin` 加进 `PATH`，gstack 的技能运行时要用。

**4. 自检。** 新开一个会话，输入 `/rndstack:start`（别的平台是 `/rndstack-start`）。它应当报出技能树概况，前提检查里 gstack、pstack 显示已就绪，并报一行“内网模式”。

**升级**：在外面重新打一个包，带进来重跑 `install.sh`。**退回联网模式**：删掉 `~/.claude/rndstack/offline`。

## 办法二：内部 git 镜像（内网有代码托管）

把三个仓库镜像到内部的 GitLab、Gitea 等，之后和联网时一样安装，只是地址换成内部的：

```sh
claude plugin marketplace add https://git.example.internal/mirror/rndstack.git
claude plugin install rndstack@rndstack
```

- pstack 的镜像要用 `scripts/upstream-backup.sh` 打出的那种结构（只含 pstack 的插件市场），或直接镜像 cursor/plugins 整仓。
- gstack 克隆到 `~/.claude/skills/gstack` 后运行 `./setup --no-browser`；它要 bun 和 npm 依赖，内网有 npm 镜像时把镜像地址交给 bun（例如环境变量 `BUN_CONFIG_REGISTRY`）。
- 这种办法下自动更新仍然能用（更新来自内部镜像）。镜像由谁、多久同步一次要有人负责。别的平台照 `AGENTS.md`“装到别的平台”，克隆地址换成内部的。
- gstack 自己的升级和更新检查指向 GitHub，内网里手工关掉：`~/.claude/skills/gstack/bin/gstack-config set auto_upgrade false`，`update_check`、`telemetry` 同理。

## 往外发什么

- rndstack 的技能和脚本不向任何地方发送数据。唯一会联网的是自动更新（`scripts/auto-update.sh`），内网模式下不联网。
- gstack 的遥测默认就是关的，离线安装时再显式关一次；它的 `/codex` 要调另一家的模型，内网里通常不可用。
- 模型请求发到哪里由平台和你们的网关决定，不归 rndstack 管。

## 验证到什么程度

- 实测过：在断开网络的 Linux x86_64 容器里，用带依赖的离线包装上 rndstack、pstack（Claude Code 插件）和 gstack，自动更新进入内网模式。打包和安装的流程另有 `scripts/test-offline.sh` 在 CI 里跑（用假的上游，不联网）。
- 没有实测：macOS 和 Windows；真实的公司内网（代理、证书、安全软件）；内部 npm 镜像这条路；WorkBuddy、DeepSeek Harness 上的安装；装好之后在真实会话里跑完整流程。遇到问题请把 `install.sh` 的输出和 `~/.claude/rndstack/gstack-setup.log` 发回来。
