#!/bin/sh
# 把 rndstack 的技能复制到指定的技能目录，每个技能目录名加 rndstack- 前缀。
# 用法：scripts/install.sh <目标目录>
# 常见目标目录（以各平台文档为准，见 README 的"安装"）：
#   WorkBuddy          ~/.workbuddy/skills
#   CodeBuddy Code     ~/.codebuddy/skills
#   DeepSeek Harness   ~/.agents/skills（也读 ~/.dsh/skills）
#   Codex              ~/.agents/skills
#   Cursor（单个项目） <项目>/.cursor/skills
# Claude Code 用插件装，不用这个脚本。
# 复制过去的技能会引用本仓库的 AGENTS.md，所以本仓库的克隆要留着；更新时 git pull 后重跑一次。
set -eu
[ $# -eq 1 ] || { echo "用法：$0 <目标目录>" >&2; exit 2; }
src=$(cd "$(dirname "$0")/.." && pwd)
dest=$1
mkdir -p "$dest"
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
  sed -i.bak \
    -e "s/^name: $name\$/name: rndstack-$name/" \
    -e 's/rndstack:\([a-z<]\)/rndstack-\1/g' \
    -e "s|\`AGENTS.md\`|\`$src/AGENTS.md\`|g" \
    "$out/SKILL.md" && rm -f "$out/SKILL.md.bak"
  echo "已安装 rndstack-$name"
  n=$((n + 1))
done
echo "共 $n 个技能，装在 $dest。入口是 rndstack-start；技能里点名的 gstack、pstack 不在时，按 $src/AGENTS.md 的对照表手工做。"
