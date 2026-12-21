#!/bin/sh
# 自动更新：每天至多一次，更新 rndstack、pstack 两个插件，并打开 gstack 自带的自动升级。
# 由 hooks/hooks.json 在会话开始时在后台调用；也可以手动运行：sh scripts/auto-update.sh --force
# 关掉：环境变量 RNDSTACK_AUTO_UPDATE=0。内网模式（不联网，只记一行）：环境变量 RNDSTACK_OFFLINE=1，
# 或存在 ~/.claude/rndstack/offline（scripts/offline-install.sh 写的）。结果写在 ~/.claude/rndstack/update.log，rndstack:start 会读最后几行。
[ "${RNDSTACK_AUTO_UPDATE:-1}" = "0" ] && exit 0
S="${RNDSTACK_STATE_DIR:-$HOME/.claude/rndstack}"
mkdir -p "$S" 2>/dev/null || exit 0
stamp="$S/last-update"; log="$S/update.log"
if [ "$1" != "--force" ] && [ -f "$stamp" ]; then
  now=$(date +%s); last=$(cat "$stamp" 2>/dev/null || echo 0)
  case "$last" in ''|*[!0-9]*) last=0 ;; esac
  [ $((now - last)) -lt 86400 ] && exit 0
fi
date +%s > "$stamp"
line() { echo "$(date '+%Y-%m-%d %H:%M') $*" >> "$log"; }

# 内网模式：不碰网络，也不去打开 gstack 的自动升级（内网里它每次都要等到超时）
if [ "${RNDSTACK_OFFLINE:-0}" = "1" ] || [ -f "$S/offline" ]; then
  day=$(cut -d' ' -f1 "$S/offline" 2>/dev/null)
  line "内网模式：没有联网更新${day:+，离线包日期 $day}。升级办法：拿新的离线包重跑 install.sh（见 docs/intranet.md）"
  exit 0
fi

# 找 claude 命令：先看 PATH，再看桌面版自带的那一份（桌面版不把它放进 PATH）
C="${RNDSTACK_CLAUDE_BIN:-}"
[ -z "$C" ] && C=$(command -v claude 2>/dev/null)
if [ -z "$C" ]; then
  for f in "$HOME/Library/Application Support/Claude/claude-code"/*/*/claude.app/Contents/MacOS/claude; do
    [ -x "$f" ] && C="$f"
  done
fi

installed="$HOME/.claude/plugins/installed_plugins.json"
if [ -n "$C" ]; then
  for pm in rndstack@rndstack pstack@cursor-plugins; do
    p=${pm%@*}; m=${pm#*@}
    if ! grep -q "\"$pm\"" "$installed" 2>/dev/null; then line "$p：未安装，跳过"; continue; fi
    "$C" plugin marketplace update "$m" >/dev/null 2>&1
    out=$("$C" plugin update "$pm" 2>&1 | tail -n 1)
    line "$p：$out"
  done
else
  line "插件：找不到 claude 命令，没有更新"
fi

# gstack 有自带的自动升级（见它的 /gstack-upgrade）：没设过就打开，用户明确关掉的不动
G="$HOME/.claude/skills/gstack/bin/gstack-config"
if [ -x "$G" ]; then
  cur=$("$G" get auto_upgrade 2>/dev/null)
  ver=$(cat "$HOME/.claude/skills/gstack/VERSION" 2>/dev/null)
  case "$cur" in
    true|1) line "gstack：自带的自动升级已开，当前 $ver" ;;
    false|0) line "gstack：自动升级被关掉了，没有动，当前 $ver" ;;
    *) if "$G" set auto_upgrade true >/dev/null 2>&1; then line "gstack：已打开自带的自动升级，当前 $ver"; else line "gstack：打开自动升级失败"; fi ;;
  esac
else
  line "gstack：未安装，跳过"
fi
tail -n 60 "$log" > "$log.tmp" 2>/dev/null && mv "$log.tmp" "$log"
exit 0
