#!/bin/sh
# 把 rndstack 的技能复制到指定的技能目录，每个技能目录名加 rndstack- 前缀。
# 用法：scripts/install.sh <目标目录>
#       scripts/install.sh --uninstall <目标目录>   删掉本脚本装过的全部技能
# 常见目标目录（以各平台文档为准，见 README 的"安装"）：
#   WorkBuddy          ~/.workbuddy/skills
#   CodeBuddy Code     ~/.codebuddy/skills
#   DeepSeek Harness   ~/.agents/skills（也读 ~/.dsh/skills）
#   Codex              ~/.agents/skills
#   Cursor（单个项目） <项目>/.cursor/skills
# Claude Code 用插件装，不用这个脚本。
# 复制过去的技能会引用本仓库的 AGENTS.md，所以本仓库的克隆要留着；更新时 git pull 后重跑一次。
# 装过哪些记在目标目录的 .rndstack-installed 里。重装时，清单里有、仓库里已经没有的（技能改名或删掉了）
# 会先删掉，不然平台照样加载这些旧技能。
set -eu
uninstall=0
if [ "${1:-}" = "--uninstall" ]; then uninstall=1; shift; fi
[ $# -eq 1 ] || { echo "用法：$0 [--uninstall] <目标目录>" >&2; exit 2; }
src=$(cd "$(dirname "$0")/.." && pwd)
dest=$1
manifest="$dest/.rndstack-installed"

# 删掉清单里有、这次不再安装的技能；--uninstall 时全部删掉
if [ -f "$manifest" ]; then
  while IFS= read -r old; do
    case "$old" in rndstack-*) ;; *) continue ;; esac
    keep=0
    if [ "$uninstall" -eq 0 ] && [ -f "$src/skills/${old#rndstack-}/SKILL.md" ]; then keep=1; fi
    if [ "$keep" -eq 0 ] && [ -d "$dest/$old" ]; then
      rm -rf "${dest:?}/$old"
      echo "已删除 $old"
    fi
  done < "$manifest"
fi
if [ "$uninstall" -eq 1 ]; then
  rm -f "$manifest"
  echo "已卸载。本仓库的克隆 $src 没有动，不要了可以自己删。"
  exit 0
fi

mkdir -p "$dest"
: > "$manifest.tmp"
n=0
for d in "$src"/skills/*/; do
  name=$(basename "$d")
  [ -f "$d/SKILL.md" ] || continue
  out="$dest/rndstack-$name"
  rm -rf "$out"
  mkdir -p "$out"
  cp -R "$d". "$out"/
  # 1. 技能名与目录名保持一致，避免和别处的同名技能冲突
  # 2. 技能之间互相指称写作 rndstack:<名称>（Claude Code 插件的写法），改成装好后的名字 rndstack-<名称>
  # 3. 技能里提到的 AGENTS.md 指向本仓库里的那份（绝对路径）
  #    （SKILL.md 和同目录的参考文件都改，参考文件里也会写 rndstack:<名称>）
  sed -i.bak -e "s/^name: $name\$/name: rndstack-$name/" "$out/SKILL.md" && rm -f "$out/SKILL.md.bak"
  for f in "$out"/*.md; do
    sed -i.bak \
      -e 's/rndstack:\([a-z<]\)/rndstack-\1/g' \
      -e "s|\`AGENTS.md\`|\`$src/AGENTS.md\`|g" \
      "$f" && rm -f "$f.bak"
  done
  echo "rndstack-$name" >> "$manifest.tmp"
  echo "已安装 rndstack-$name"
  n=$((n + 1))
done
mv "$manifest.tmp" "$manifest"
echo "共 $n 个技能，装在 $dest。入口是 rndstack-start；技能里点名的 gstack、pstack 不在时，按 $src/AGENTS.md 的对照表手工做。"
