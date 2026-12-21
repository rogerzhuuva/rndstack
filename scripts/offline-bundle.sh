#!/bin/sh
# 打离线包：把 rndstack、gstack、pstack 装进一个 tar.gz，带进没有外网的机器（公司内网）后用包里的 install.sh 安装。
# 在能上网的机器上运行。用法：
#   scripts/offline-bundle.sh [选项] <输出目录>
# 选项：
#   --gstack <目录或 tar.gz>   gstack 的来源。不给就下载 rndstack 发布 upstream-backup 里的 gstack.tar.gz
#   --pstack <目录或 tar.gz>   pstack 的来源，要是 scripts/upstream-backup.sh 打出的那种结构（顶层有
#                              .claude-plugin/marketplace.json 和 harness/pstack/）。不给就下载备份里的 pstack.tar.gz
#   --no-gstack / --no-pstack  不带这一个（内网已有镜像，或不打算用）
#   --gstack-deps              在包里预先装好 gstack 的依赖（bun install），并带上本机的 bun。内网没有 npm 镜像时用。
#                              依赖里有按平台编译的文件：打包的机器要和内网机器同一种系统和处理器架构。包会大几百兆。
# 环境变量 RNDSTACK_BACKUP_URL 可以把下载地址换成内部镜像。
# 输出：<输出目录>/rndstack-offline-<日期>.tar.gz 和同名的 .sha256。做法和限制见 docs/intranet.md。
set -eu
gsrc=; psrc=; want_g=1; want_p=1; deps=0
while [ $# -gt 1 ]; do
  case "$1" in
    --gstack) gsrc=$2; shift 2 ;;
    --pstack) psrc=$2; shift 2 ;;
    --no-gstack) want_g=0; shift ;;
    --no-pstack) want_p=0; shift ;;
    --gstack-deps) deps=1; shift ;;
    *) echo "不认识的选项：$1" >&2; exit 2 ;;
  esac
done
[ $# -eq 1 ] || { sed -n '2,14p' "$0" | sed 's/^# \{0,1\}//' >&2; exit 2; }
src=$(cd "$(dirname "$0")/.." && pwd)
mkdir -p "$1"
out=$(cd "$1" && pwd)
BU=${RNDSTACK_BACKUP_URL:-https://github.com/rogerzhuuva/rndstack/releases/download/upstream-backup}
fail() { echo "$1" >&2; exit 1; }
work=$(mktemp -d)
trap 'rm -rf "${work:?}"' EXIT
root="$work/rndstack-offline"
mkdir -p "$root/rndstack"

# 取一个来源放到 $root/<名>：目录就复制（不带 .git），tar.gz 就解开，空就下载
fetch() { # <名> <来源> <备份文件名> <解开后的顶层目录名>
  name=$1; from=$2; file=$3; top=$4
  if [ -z "$from" ]; then
    echo "下载 $BU/$file"
    curl -fsSL --retry 2 -o "$work/$file" "$BU/$file" || fail "下载 $file 失败。可以用 --$name 指定本机已有的目录或 tar.gz，或用 --no-$name 不带它"
    from="$work/$file"
  fi
  if [ -d "$from" ]; then
    mkdir -p "$root/$top"
    (cd "$from" && tar -cf - --exclude=.git --exclude=./test .) | tar -xf - -C "$root/$top"
  elif [ -f "$from" ]; then
    tar -xzf "$from" -C "$root"
    [ -d "$root/$top" ] || fail "$from 解开后没有 $top/ 目录"
  else
    fail "找不到 $name 的来源：$from"
  fi
}

# rndstack 自己：是 git 仓库就只收已提交的文件
if git -C "$src" rev-parse --git-dir >/dev/null 2>&1; then
  git -C "$src" archive --format=tar HEAD | tar -xf - -C "$root/rndstack"
  rcommit=$(git -C "$src" rev-parse HEAD)
  [ -z "$(git -C "$src" status --porcelain)" ] || echo "提示：工作区有没提交的改动，离线包里只有已提交的内容" >&2
else
  (cd "$src" && tar -cf - .) | tar -xf - -C "$root/rndstack"
  rcommit=unknown
fi
ver() { sed -n 's/.*"version": *"\([^"]*\)".*/\1/p' "$1" | head -n 1; }
rver=$(ver "$root/rndstack/.claude-plugin/plugin.json")

gver=none; pver=none; depnote=none
if [ "$want_g" -eq 1 ]; then
  fetch gstack "$gsrc" gstack.tar.gz gstack
  [ -f "$root/gstack/setup" ] && [ -f "$root/gstack/VERSION" ] || fail "gstack 的来源里没有 setup 和 VERSION，不像 gstack 仓库"
  gver=$(cat "$root/gstack/VERSION")
  if [ "$deps" -eq 1 ]; then
    bun=$(command -v bun 2>/dev/null) || fail "--gstack-deps 需要本机装了 bun"
    echo "预装 gstack 依赖（bun install）"
    (cd "$root/gstack" && "$bun" install --frozen-lockfile >/dev/null) || fail "bun install 失败"
    mkdir -p "$root/bin" && cp "$bun" "$root/bin/bun"
    depnote="$(uname -s) $(uname -m)，bun $("$bun" --version)"
  fi
fi
if [ "$want_p" -eq 1 ]; then
  fetch pstack "$psrc" pstack.tar.gz pstack-backup
  [ -f "$root/pstack-backup/.claude-plugin/marketplace.json" ] || fail "pstack 的来源顶层没有 .claude-plugin/marketplace.json（要 scripts/upstream-backup.sh 打出的结构）"
  pver=$(ver "$root/pstack-backup/harness/pstack/claude-code/.claude-plugin/plugin.json")
fi
[ ! -f "$work/SOURCES.txt" ] || cp "$work/SOURCES.txt" "$root/"
[ -n "$gsrc$psrc" ] || curl -fsSL -o "$root/SOURCES.txt" "$BU/SOURCES.txt" 2>/dev/null || true

day=$(date +%Y%m%d)
cat > "$root/BUNDLE.txt" <<EOT
# RnDStack 离线包。安装：解开后运行 sh install.sh，说明见 rndstack/docs/intranet.md
date | $day
rndstack | $rver | $rcommit
gstack | $gver
pstack | $pver
gstack-deps | $depnote
EOT
printf '%s\n' '#!/bin/sh' 'exec sh "$(dirname "$0")/rndstack/scripts/offline-install.sh" "$@"' > "$root/install.sh"
tarball="$out/rndstack-offline-$day.tar.gz"
tar -czf "$tarball" -C "$work" rndstack-offline
(cd "$out" && sha256sum "$(basename "$tarball")" > "$(basename "$tarball").sha256")
grep -v '^#' "$root/BUNDLE.txt"
echo "已生成 $tarball（$(du -h "$tarball" | cut -f1)）。带进内网后：tar -xzf 解开，运行 sh rndstack-offline/install.sh"
