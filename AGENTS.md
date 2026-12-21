# 给代理看的入口

这个仓库是一组开发方法技能。你不是 Claude Code 也能用：每个技能是 `skills/<名称>/SKILL.md` 一个文件，开头的 `description` 写了它做什么、什么时候该用。

## 怎么用

1. 先读 `skills/flow/SKILL.md`。用户点名一套连招（例如“走报告到投稿”）时，照 `skills/start/combos.md` 做：一招做完提示并进入下一招。它说明一件事从提出到交付分哪些阶段、每个阶段用哪个技能。要直接开工，照 `skills/start/SKILL.md` 做：它查前提、判断项目在哪个阶段、进入该阶段的技能。
2. 用户的请求对上某个技能的 `description` 时，把那个 `SKILL.md` 整篇读完再动手，照"做法"和"规则"执行。
3. 技能里写 `rndstack:<名称>` 的地方，指的就是 `skills/<名称>/SKILL.md`；用安装脚本装好后，名字是 `rndstack-<名称>`。

## 技能里提到的其它工具不在时

技能会点名 gstack 和 pstack 的技能。你的环境里没有它们时，不要跳过那一步，按下表做同样的事，并在给用户的总结里写明"这一步没有用某某工具，是按说明手工做的"。

| 技能里写的 | 没有时怎么做 |
|---|---|
| gstack `/office-hours` | 先问清要解决的问题、给谁用、不做什么，写成一页设计文档请用户批准 |
| gstack `/spec` | 把含糊的要求写成规格：范围、不做什么、验收条件、怎么验证，请用户批准 |
| gstack `/autoplan` | 从范围、界面、工程三个角度各审一遍设计，每条意见写成可照做的规定，改变用户已定方向的留给用户决定 |
| gstack `/plan-ceo-review`、`/plan-eng-review` | 只审一个角度：前者审前提、范围、替代方案，后者审架构、数据流、边界情况、测试 |
| gstack `/codex` | 换一个不同的模型独立审一遍，不给它看第一个模型的结论；做不到就写明"只有一个来源" |
| gstack `/digital-twin` | 照官方接口文档写一个本地的假服务端，对着它验证调用的形状；真实调用留作待办 |
| gstack `/eval-plan` | 实验前写下指标、门槛、参与比较的方案、对照、停止规则 |
| gstack `/review`、`/qa` | 逐行读改动找错；把程序跑起来按用户的用法走一遍 |
| gstack `/design-review` | 列出两三类具体用户和他们要办的事；逐页量字号、对比度、点击区高度、标题层级，再按层级、文字、间距、交互状态、手机、文案逐项看；问题写成“编号、问题、改法、状态”的表，逐条改完再按表复查 |
| gstack `/qa-only` | 同 `/qa`，但只写问题清单，不改代码 |
| gstack `/build-check` | 把项目的测试、类型检查、格式检查、构建逐个跑一遍，修到全部通过 |
| gstack `/gstack-ship` | 跑通测试，提交，推送，开合并请求 |
| gstack `/document-release` | 对着这次改动逐个读 README 和文档，过期的地方改掉 |
| gstack `/land-and-deploy`、`/canary` | 只在用户明确要求时：合并，按项目的办法部署，部署后看一阵日志和关键页面 |
| gstack `/freeze`、`/unfreeze` | 在任务说明里写明只许动哪个目录，交回前用 `git status` 核对没有动别处 |
| gstack `/context-save`、`/context-restore` | 把做到哪、下一步、未决的事写进会话记录并推送；回来时先读它 |
| gstack `/retro` | 读这段时间的 `git log`，列出做了什么、哪些文件反复改 |
| gstack `/learn` | 项目自己的经验记在项目仓库的说明文件里 |
| gstack `/make-pdf` | 用本机已有的转换工具把 Markdown 转成 PDF；没有工具就交 Markdown 并说明 |
| gstack `/gstack-upgrade` | 在 gstack 的检出目录里 `git pull`，再运行 `./setup` |
| gstack `/write-skill` | 手工删技能正文里重复和用不上的话，每删一条规则先看它的出处 |
| pstack `setup-pstack` | 没有可配的，跳过并说明用的是哪个模型 |
| pstack `poteto-mode`、`tdd`、`architect` | 先写出类型和接口，再写会失败的测试，再写实现，结论附运行输出 |
| pstack `figure-it-out`、`principle-explain-the-number` | 先写下分几步、每步怎么验；每个量出来的数先说清它受什么限制、排除了哪些别的解释 |
| pstack `how`、`why` | 读代码和提交历史回答"它怎么跑""当初为什么这样定"，每个论断附文件路径或提交号 |
| pstack `swarm` | 逐个派出子代理，各写各的文件，全部收回后合成一份 |
| pstack `blast-radius` | 搜出改动之外所有用到被改代码的地方，挑最可能坏的一处实际跑一遍 |
| pstack `show-me-your-work` | 每做一个决定，在一个表格文件里记一行：时间、决定、原因、证据、结果 |
| pstack `recall`、`ketchup` | 读会话记录、`git log` 和未合并的分支，写一段"现在到哪了"；给用户的那份把等他定的事逐条列出 |
| pstack `reflect`、`correct` | 回看对话找被纠正的地方；同一个错出现第二次，先试用脚本或测试挡住，再考虑写成规则 |
| pstack `technical-writing`、`unslop` | 手工改：一句只说一件事，删套话和重复，数字和限定语不动 |
| pstack `principle-never-block-on-the-human` | 可逆的事不停下来问：按合理的默认值做，做完把做了什么、为什么告诉用户；不可逆和对外的事照旧先确认 |
| pstack `arena` | 同一问题让几条路线各做一版，用同一批数据比 |
| pstack `interrogate` | 另起一个只读的审查者专门找错，每条发现附可重跑的命令 |

## 不变的几条

- 改变用户已定方向的建议不自动采纳，交给用户定。
- 没有核实过的说法标"未核实"。
- 秘密、内部地址、客户信息不进这个仓库。
- 技能里新点名 gstack、pstack 的技能，登记进 `scripts/external-skills.txt` 并在上表补一行；提交前 `scripts/external-skills.py` 要通过。
- 往这个仓库加新经验按 `skills/distill/SKILL.md`。技能总数上限 66 个；技能的分支、层、前置、连招、灰格和草稿只在 `scripts/skill-tree.txt` 里改；草稿放在 `drafts/<名>/SKILL.md`，不随插件安装，用过之后按 distill 转正；增删或改名技能后运行 `scripts/skill-tree.py`，提交前 `scripts/skill-tree.py --check` 要通过。改了技能的 description 或新增、转正技能，在 `scripts/triggers.txt` 里补上用户会怎么说，`scripts/trigger-check.py` 要通过；本机登录了 Claude Code 时可以用 `--run` 真跑一遍。每个技能有一个线条图标 `docs/icons/<名称>.svg`，新技能照 `docs/icons/README.md` 画；介绍页 `docs/index.html` 的样式也以那份说明为准。

## 内网或没有外网时

`~/.claude/rndstack/offline` 存在，或者访问外部网站、GitHub 一律失败，就是在内网里。安装办法见 `docs/intranet.md`。技能照常用，下面这些做法要换：

| 平时的做法 | 内网里怎么做 |
|---|---|
| 上网查文献、查资料（`literature-scan`、`evidence-first`） | 只用能拿到的来源：用户给的文件、内部文献库和知识库、本机已有的源码和依赖包里的文档。范围写明“只查了哪些来源”，查不到的标“未核实（无外网）”，把要到外网查的条目列成清单交给用户，不凭记忆补引用 |
| 读开源库的线上源码和文档 | 读本机已装的依赖包里的源码（`node_modules`、`site-packages` 等）和内部镜像；版本以本机装的为准 |
| 换一个模型交叉验证、gstack `/codex` | 内网只有一种模型时，另开不带上下文的会话独立重做，或用程序和测试核验；说明没有做跨模型验证 |
| 自动更新、`/gstack-upgrade` | 不联网更新。升级靠新的离线包或内部镜像，报告里写当前版本和离线包日期，不说“已是最新” |
| gstack 的浏览器（`/qa`、`/design-review` 的截图） | 离线安装没带浏览器。机器上有 Chromium 就把 `GSTACK_CHROMIUM_PATH` 指向它；没有就手工走查，并说明没有截图 |
| 推送到 GitHub、开 PR（`/gstack-ship`） | 换成内部代码托管的等效做法（推送到内部远程、开合并请求）。不把内部代码推到外网 |
| 云端会话（`cloud-setup`、`handoff` 挪到云端） | 不适用。交接只在内网的机器之间做，照 `handoff` 写交接说明 |
| `scripts/trigger-check.py --run` | 需要登录的 Claude Code；内网里只跑不带 `--run` 的静态检查 |
| gstack、pstack 没装上 | 照上面“技能里提到的其它工具不在时”的对照表手工做 |

内部地址、代理账号、网关密钥不写进仓库和会话记录。

## 上游备份

gstack、pstack 默认从原址装。原址取不到时，从本仓库的发布 `upstream-backup` 取备份包（`https://github.com/rogerzhuuva/rndstack/releases/download/upstream-backup/<文件名>`）：

- `gstack.tar.gz`：gstack 整个仓库（去掉测试）。解到 `~/.claude/skills/`，得到 `~/.claude/skills/gstack`，在里面运行 `./setup --pack ops,dev-tools,release,design`。
- `pstack.tar.gz`：pstack 插件和只含它的插件市场文件。解到一个长期保留的目录，`claude plugin marketplace add <目录>/pstack-backup`，再 `claude plugin install pstack@cursor-plugins`。
- `SOURCES.txt`：两个包对应的上游地址、提交、版本、打包时间和 sha256。

用了备份就告诉用户，并说明是哪个版本。备份由 `.github/workflows/external-skills.yml` 每周更新，只在 `scripts/external-skills.py --upstream` 通过后才更新；打包脚本是 `scripts/upstream-backup.sh`。云端安装脚本已写好自动回落，见 `skills/cloud-setup/SKILL.md`。

## 装到别的平台

用户把这个仓库的地址交给你、要你"装上这些技能"时，照下面做。Claude Code 不走这里，用插件装（见 README）。

1. 把仓库克隆到一个长期保留的位置，例如 `git clone https://github.com/rogerzhuuva/rndstack.git ~/rndstack`；已经有了就在里面 `git pull`。装好的技能会引用这份克隆里的 `AGENTS.md`，克隆不能删。
2. 按你所在的平台选技能目录，运行 `sh ~/rndstack/scripts/install.sh <技能目录>`。它把 <!-- skill-count -->19<!-- /skill-count --> 个技能复制成 `rndstack-<名称>`，并把技能之间的互相指称改成装好后的名字。

| 平台 | 技能目录 | 依据 |
|---|---|---|
| WorkBuddy | `~/.workbuddy/skills` | 官方文档只写了在"专家·技能·连接器"里上传技能包，没写本地目录；这个目录取自社区教程，未经官方文档确认 |
| CodeBuddy Code | `~/.codebuddy/skills`（只给一个项目用：`<项目>/.codebuddy/skills`） | 腾讯云 CodeBuddy Code 文档"Skills 功能" |
| DeepSeek Harness | `~/.agents/skills` 或 `~/.dsh/skills`（只给一个项目用：`<项目>/.agents/skills`、`<项目>/.dsh/skills`） | deepseek-harness 仓库 `packages/skill/skill-filesystem/README.md`。只认技能目录下一层的 `<名称>/SKILL.md`，所以不能把整个仓库丢进去，要用安装脚本 |
| Codex | `~/.agents/skills` | gstack `docs/hosts.md` |
| Cursor | `<项目>/.cursor/skills` | |
| 其它读 `SKILL.md` 的平台 | 平台文档里的用户级技能目录 | |

3. 装 gstack（可选，没有就按上面的对照表手工做）：gstack 自己支持 Claude Code、Codex 和十来个实验性平台（`./setup --host <平台>`，列表见 gstack 的 `docs/hosts.md`）。不在列表里的平台（WorkBuddy、DeepSeek Harness 都不在），克隆 gstack 后在检出目录里运行 `./setup --pack ops,dev-tools,release,design`，再运行 `bin/gstack-harness register generic --skills-dir <技能目录>`，它在技能目录里放一个列出其余 gstack 技能的路由技能 `gstack`。这一步依赖 bun，未在这两个平台上实测。
4. pstack 只出了 Cursor 和 Claude Code 两个版本，别的平台装不上，按上面的对照表手工做。
5. 告诉用户：装了哪些、装在哪；入口是 `rndstack-start`（能用斜杠命令的平台输入 `/rndstack-start`）；gstack、pstack 哪个没装、改成手工做；`rndstack-cloud-setup` 只适用于 Claude Code 的云端会话，别的平台用不上。
6. 更新：在克隆里 `git pull`，再跑一次第 2 步；改了名或删掉的技能会被清掉。卸载：`sh ~/rndstack/scripts/install.sh --uninstall <技能目录>`。

技能里写的 `~/.claude/...` 路径和 `claude plugin ...` 命令是 Claude Code 上的做法；在别的平台遇到时，按这一节和上面的对照表换成等效的做法，并在总结里写明。
