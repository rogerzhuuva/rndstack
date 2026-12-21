#!/bin/sh
# 在没有外网的机器上，从离线包安装 rndstack、pstack、gstack。离线包由 scripts/offline-bundle.sh 打出。
# 用法（在解开的离线包里）：sh install.sh [选项]
# 选项：
#   --skills-dir <目录>   另外把 rndstack 的技能装到这个平台的技能目录（WorkBuddy、DeepSeek Harness 等，
#                         目录见 scripts/install.sh 开头）。可以写多次
#   --no-claude           不动 Claude Code 的插件（只装别的平台时用）
#   --no-gstack           不装 gstack
# 它做的事：把包里的 rndstack、pstack 复制到 ~/.claude/rndstack-offline（装好后不能删，插件从这里读），
# 当成本地插件市场加进 Claude Code 并安装两个插件；把 gstack 放到 ~/.claude/skills/gstack 并运行它的 setup；
# 关掉三者联网的自动更新。全程不访问网络。再次运行就是用新包升级。说明见 docs/intranet.md。
set -u
dirs=; do_claude=1; do_g=1
while [ $# -gt 0 ]; do
  case "$1" in
    --skills-dir) [ $# -ge 2 ] || { echo "--skills-dir 后面要跟目录" >&2; exit 2; }
      dirs="$dirs
$2"; shift 2 ;;
    --no-claude) do_claude=0; shift ;;
    --no-gstack) do_g=0; shift ;;
    *) echo "不认识的选项：$1" >&2; exit 2 ;;
  esac
done
bundle=$(cd "$(dirname "$0")/../.." && pwd)
[ -f "$bundle/BUNDLE.txt" ] && [ -d "$bundle/rndstack/skills" ] || { echo "这不是解开的离线包：$bundle 里没有 BUNDLE.txt。离线包用 scripts/offline-bundle.sh 打" >&2; exit 1; }
field() { sed -n "s/^$1 | //p" "$bundle/BUNDLE.txt" | head -n 1; }
day=$(field date)
home="${RNDSTACK_OFFLINE_HOME:-$HOME/.claude/rndstack-offline}"
state="${RNDSTACK_STATE_DIR:-$HOME/.claude/rndstack}"
report=""
say() { report="$report
- $1"; echo "$1"; }

# 1. 把 rndstack、pstack 放到固定位置。先复制到旁边，成功后再换，失败不留半截
mkdir -p "$(dirname "$home")" "$state" || exit 1
rm -rf "$home.new"
mkdir -p "$home.new" || exit 1
for d in rndstack pstack-backup; do
  [ -d "$bundle/$d" ] || continue
  cp -R "$bundle/$d" "$home.new/$d" || { echo "复制 $d 失败" >&2; rm -rf "$home.new"; exit 1; }
done
cp "$bundle/BUNDLE.txt" "$home.new/"
[ ! -f "$bundle/SOURCES.txt" ] || cp "$bundle/SOURCES.txt" "$home.new/"
rm -rf "$home.old"
[ ! -d "$home" ] || mv "$home" "$home.old"
mv "$home.new" "$home" && rm -rf "$home.old"
# 内网标记：scripts/auto-update.sh 看到它就不联网
printf '%s | %s\n' "$day" "$home" > "$state/offline"
say "rndstack $(field rndstack | cut -d' ' -f1)、pstack $(field pstack) 已放到 $home（离线包日期 $day）"

# 2. Claude Code 插件：本地目录当插件市场
if [ "$do_claude" -eq 1 ]; then
  C="${RNDSTACK_CLAUDE_BIN:-}"
  [ -n "$C" ] || C=$(command -v claude 2>/dev/null)
  if [ -z "$C" ]; then
    for f in "$HOME/Library/Application Support/Claude/claude-code"/*/*/claude.app/Contents/MacOS/claude; do
      [ -x "$f" ] && C="$f"
    done
  fi
  if [ -n "$C" ]; then
    for item in "rndstack rndstack rndstack" "cursor-plugins pstack pstack-backup"; do
      set -- $item
      [ -d "$home/$3" ] || continue
      # 同名市场可能是以前联网时加的：先去掉再从本地目录加，插件跟着重装
      "$C" plugin marketplace remove "$1" >/dev/null 2>&1
      if "$C" plugin marketplace add "$home/$3" >/dev/null 2>&1 && "$C" plugin install "$2@$1" >/dev/null 2>&1; then
        say "Claude Code 插件 $2 已安装（本地市场 $home/$3）。新开一个会话后生效"
      else
        say "Claude Code 插件 $2 没装上。手工做：claude plugin marketplace add \"$home/$3\" && claude plugin install $2@$1"
      fi
    done
  else
    say "没找到 claude 命令，Claude Code 插件没有装。装好 Claude Code 后重跑，或只用 --skills-dir 装到别的平台"
  fi
fi

# 3. gstack
G="$HOME/.claude/skills/gstack"
if [ "$do_g" -eq 1 ] && [ -d "$bundle/gstack" ]; then
  if [ -e "$G" ]; then
    rm -rf "$G.before-offline"
    mv "$G" "$G.before-offline" && say "原有的 gstack 挪到了 $G.before-offline，确认新的能用后可以删"
  fi
  mkdir -p "$(dirname "$G")" && cp -R "$bundle/gstack" "$G" || say "复制 gstack 失败"
  if [ -x "$bundle/bin/bun" ] && ! command -v bun >/dev/null 2>&1; then
    mkdir -p "$HOME/.bun/bin" && cp "$bundle/bin/bun" "$HOME/.bun/bin/bun" && chmod +x "$HOME/.bun/bin/bun"
    say "bun 装到了 $HOME/.bun/bin/bun。把 $HOME/.bun/bin 加进 PATH，gstack 的技能运行时要用"
  fi
  PATH="$HOME/.bun/bin:$PATH"; export PATH
  if ! command -v bun >/dev/null 2>&1; then
    say "gstack 已复制但没有运行 setup：机器上没有 bun。装 bun（内部软件源，或用 offline-bundle.sh --gstack-deps 重新打包）后运行：cd $G && ./setup --no-browser"
  elif [ ! -d "$G/node_modules" ] && [ -z "${BUN_CONFIG_REGISTRY:-}${NPM_CONFIG_REGISTRY:-}${npm_config_registry:-}" ]; then
    say "gstack 已复制但没有运行 setup：包里没带依赖，也没有设内部 npm 镜像。设 BUN_CONFIG_REGISTRY=<内部镜像地址> 后运行 cd $G && ./setup --no-browser，或用 offline-bundle.sh --gstack-deps 重新打包"
  elif (cd "$G" && GSTACK_INSTALL_BUN=0 ./setup --no-browser -q --pack ops,dev-tools,release,design </dev/null >"$state/gstack-setup.log" 2>&1); then
    say "gstack $(cat "$G/VERSION" 2>/dev/null) 已安装（没装它的浏览器；要用就把 GSTACK_CHROMIUM_PATH 指向机器上已有的 Chromium）"
  else
    say "gstack 的 setup 失败，日志在 $state/gstack-setup.log。这不影响 rndstack：技能里点名 gstack 的地方按 AGENTS.md 的对照表手工做"
  fi
  # 关掉 gstack 联网的升级、检查和遥测。内网里它们只会超时
  if [ -x "$G/bin/gstack-config" ]; then
    for kv in "auto_upgrade false" "update_check false" "telemetry off"; do
      set -- $kv
      "$G/bin/gstack-config" set "$1" "$2" >/dev/null 2>&1 || say "gstack 配置 $1=$2 没设上，手工运行：$G/bin/gstack-config set $1 $2"
    done
  fi
elif [ "$do_g" -eq 1 ]; then
  say "离线包里没有 gstack，跳过。技能里点名 gstack 的地方按 AGENTS.md 的对照表手工做"
fi

# 4. 别的平台的技能目录
printf '%s\n' "$dirs" | while IFS= read -r d; do
  [ -n "$d" ] || continue
  if sh "$home/rndstack/scripts/install.sh" "$d" >/dev/null; then
    echo "- rndstack 的技能已装到 $d（入口 rndstack-start）"
  else
    echo "- 装到 $d 失败，单独运行看报错：sh $home/rndstack/scripts/install.sh \"$d\""
  fi
done

echo
echo "内网模式已打开（$state/offline）：rndstack 不再联网更新。升级办法：拿新的离线包重跑本脚本。"
echo "哪些功能在内网要换做法，见 $home/rndstack/AGENTS.md 的“内网或没有外网时”。"
