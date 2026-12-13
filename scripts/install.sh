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
fail() {
  echo "$1" >&2
  exit 1
}
[ -n "$dest" ] || fail "目标目录不能为空"
case "$dest" in -*) dest="./$dest" ;; esac
manifest="$dest/.rndstack-installed"
if [ -L "$manifest" ] || { [ -e "$manifest" ] && [ ! -f "$manifest" ]; }; then
  fail "安装清单必须是普通文件：$manifest"
fi
# 在第一次删除之前检查整份清单。只接受单层目录名。
check_name() {
  case "$1" in
    rndstack-|*[!a-z0-9-]*) fail "无效的技能目录名：$1" ;;
    rndstack-*) ;;
    *) fail "无效的技能目录名：$1" ;;
  esac
  [ ! -L "$dest/$1" ] || fail "请先移走同名符号链接：$dest/$1"
}
if [ -f "$manifest" ]; then
  while IFS= read -r old || [ -n "$old" ]; do
    check_name "$old"
  done < "$manifest"
fi

remove_old() {
  [ -f "$manifest" ] || return 0
  while IFS= read -r old || [ -n "$old" ]; do
    if [ "$uninstall" -eq 0 ] && [ -d "$stage/$old" ]; then continue; fi
    if [ -d "$dest/$old" ]; then
      rm -rf "${dest:?}/$old"
      echo "已删除 $old"
    fi
  done < "$manifest"
}
if [ "$uninstall" -eq 1 ]; then
  remove_old
  rm -f "$manifest"
  echo "已卸载。本仓库的克隆 $src 没有动，不要了可以自己删。"
  exit 0
fi

mkdir -p "$dest"
for d in "$src"/skills/*/; do
  [ -f "$d/SKILL.md" ] || continue
  entry="rndstack-$(basename "$d")"
  check_name "$entry"
  if [ -e "$dest/$entry" ]; then
    [ -d "$dest/$entry" ] && [ -f "$manifest" ] && grep -Fxq "$entry" "$manifest" ||
      fail "同名文件或目录不在安装清单中，请先备份并移走：$dest/$entry"
  fi
done

# 复制和改写全部成功后再动旧安装。
stage=$(mktemp -d "$dest/.rndstack.XXXXXXXX")
trap 'rm -rf "${stage:?}"' EXIT
escaped_src=$(printf '%s\n' "$src" | sed 's/[\\&|]/\\&/g')
n=0
for d in "$src"/skills/*/; do
  name=$(basename "$d")
  [ -f "$d/SKILL.md" ] || continue
  out="$stage/rndstack-$name"
  mkdir -p "$out"
  cp -R "$d". "$out"/
  # 1. 技能名与目录名保持一致，避免和别处的同名技能冲突
  # 2. 技能之间互相指称写作 rndstack:<名称>（Claude Code 插件的写法），改成装好后的名字 rndstack-<名称>
  # 3. 技能里提到的 AGENTS.md 指向本仓库里的那份（绝对路径）
  #    （SKILL.md 和同目录的参考文件都改，参考文件里也会写 rndstack:<名称>）
  sed -i.bak -e "s/^name: $name\$/name: rndstack-$name/" "$out/SKILL.md"
  rm -f "$out/SKILL.md.bak"
  for f in "$out"/*.md; do
    sed -i.bak \
      -e 's/rndstack:\([a-z<]\)/rndstack-\1/g' \
      -e "s|\`AGENTS.md\`|\`$escaped_src/AGENTS.md\`|g" \
      "$f"
    rm -f "$f.bak"
  done
  echo "rndstack-$name" >> "$stage/manifest"
  n=$((n + 1))
done
[ "$n" -gt 0 ] || fail "没有找到可安装的技能"
remove_old
while IFS= read -r entry; do
  rm -rf "${dest:?}/$entry"
  mv "$stage/$entry" "$dest/$entry"
  echo "已安装 $entry"
done < "$stage/manifest"
mv "$stage/manifest" "$manifest"
echo "共 $n 个技能，装在 ${dest}。入口是 rndstack-start；技能里点名的 gstack、pstack 不在时，按 $src/AGENTS.md 的对照表手工做。"
