#!/bin/sh
# 把 gstack、pstack 打成备份包，供原址不可用时安装。
# 用法：scripts/upstream-backup.sh <gstack 检出目录> <cursor/plugins 检出目录> <输出目录>
#
# 两个检出都要是 git 仓库（打包用 git archive，只收已提交的文件）。输出：
#   gstack.tar.gz  gstack 整个仓库，去掉 test/。gstack 的技能共用 bin/、lib/ 和 ./setup，
#                  单拷几个技能目录跑不起来，所以整仓备份。解开后照原样运行 ./setup。
#   pstack.tar.gz  cursor/plugins 里与 pstack 有关的部分：.claude-plugin/marketplace.json（只留 pstack 一项）、
#                  harness/pstack/（Claude Code 装的就是这里）、pstack/（Cursor 版）。解开后可当本地插件市场添加。
#   SOURCES.txt    每个包对应的上游地址、提交、版本、打包时间、sha256。
# 两个上游都是 MIT 许可证，包里保留各自的 LICENSE（gstack 另有 NOTICE.md 和 licenses/）。
set -eu
[ $# -eq 3 ] || { echo "用法：$0 <gstack 目录> <plugins 目录> <输出目录>" >&2; exit 2; }
g=$(cd "$1" && pwd)
p=$(cd "$2" && pwd)
mkdir -p "$3"
out=$(cd "$3" && pwd)

for f in "$g/LICENSE" "$g/NOTICE.md" "$p/pstack/LICENSE" "$p/harness/pstack/claude-code/LICENSE" "$p/.claude-plugin/marketplace.json"; do
  [ -f "$f" ] || { echo "缺少 $f，上游结构变了，先查清再备份" >&2; exit 1; }
done

git -C "$g" archive --format=tar.gz --prefix=gstack/ -o "$out/gstack.tar.gz" HEAD -- . ':(exclude)test'

tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
mkdir -p "$tmp/pstack-backup/.claude-plugin"
git -C "$p" archive --format=tar HEAD -- pstack harness/pstack | tar -x -C "$tmp/pstack-backup"
python3 - "$p/.claude-plugin/marketplace.json" "$tmp/pstack-backup/.claude-plugin/marketplace.json" <<'PY'
import json, sys
d = json.load(open(sys.argv[1], encoding="utf-8"))
d["plugins"] = [x for x in d["plugins"] if x["name"] == "pstack"]
if len(d["plugins"]) != 1:
    sys.exit("marketplace.json 里找不到 pstack")
json.dump(d, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=2)
PY
tar -czf "$out/pstack.tar.gz" -C "$tmp" pstack-backup

now=$(date -u +%Y-%m-%dT%H:%M:%SZ)
pver=$(python3 -c 'import json,sys;print(json.load(open(sys.argv[1]))["version"])' "$p/harness/pstack/claude-code/.claude-plugin/plugin.json")
sha() { sha256sum "$1" | cut -d' ' -f1; }
cat > "$out/SOURCES.txt" <<EOF
# RnDStack 的上游备份。默认仍从原址安装，原址不可用时才用这里的包。
# 两个上游都是 MIT 许可证，包内保留了原 LICENSE 和出处。
gstack | https://github.com/garrytan/gstack | $(git -C "$g" rev-parse HEAD) | $(cat "$g/VERSION") | $now | $(sha "$out/gstack.tar.gz")
pstack | https://github.com/cursor/plugins | $(git -C "$p" rev-parse HEAD) | $pver | $now | $(sha "$out/pstack.tar.gz")
EOF
cat "$out/SOURCES.txt"
