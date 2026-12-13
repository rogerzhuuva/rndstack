#!/bin/sh
# 在隔离目录里测试，绝不读写本机的技能目录。
set -eu
root=$(cd "$(dirname "$0")/.." && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "${tmp:?}"' EXIT
dest="$tmp/skills with spaces"
repo="$tmp/R&D | Stack"
mkdir -p "$repo/scripts" "$dest/rndstack-start"
cp "$root/scripts/install.sh" "$repo/scripts/"
cp -R "$root/skills" "$repo/"
run_install() {
  sh "$repo/scripts/install.sh" "$@" "$dest" > "$tmp/log"
}
expect_failure() {
  if run_install "$@" 2>"$tmp/error"; then
    echo "应拒绝操作，却返回了成功" >&2
    exit 1
  fi
}
manifest="$dest/.rndstack-installed"
touch "$dest/rndstack-start/mine"
expect_failure
test -f "$dest/rndstack-start/mine"
test ! -e "$dest/rndstack-flow"
test ! -e "$dest/rndstack-cloud-setup/old"
mv "$dest/rndstack-start" "$dest/rndstack-personal"
run_install
for file in "$repo"/skills/*/SKILL.md; do
  name=$(basename "$(dirname "$file")")
  grep -Fxq "rndstack-$name" "$manifest"
  grep -Fxq "name: rndstack-$name" "$dest/rndstack-$name/SKILL.md"
done
grep -Fq 'rndstack-start' "$dest/rndstack-start/combos.md"
grep -Fq "$repo/AGENTS.md" "$dest/rndstack-start/SKILL.md"
# 模拟改写途中失败，旧文件和清单都应保留。
mkdir "$tmp/bin"
printf '%s\n' '#!/bin/sh' 'case "$1" in -i.bak) exit 1 ;; esac' 'exec /usr/bin/sed "$@"' > "$tmp/bin/sed"
chmod +x "$tmp/bin/sed"
cp "$manifest" "$tmp/before"
touch "$dest/rndstack-cloud-setup/old"
(export PATH="$tmp/bin:$PATH"; expect_failure)
test -f "$dest/rndstack-cloud-setup/old"
cmp "$manifest" "$tmp/before"
mv "$repo/skills/flow" "$tmp/flow"
run_install
test ! -e "$dest/rndstack-flow"
cp "$manifest" "$tmp/saved"
mkdir "$dest/rndstack-other"
echo 'rndstack-other/../rndstack-personal' >> "$manifest"
expect_failure --uninstall
test -f "$dest/rndstack-personal/mine"
test -f "$dest/rndstack-start/SKILL.md"
mv "$tmp/saved" "$manifest"
run_install --uninstall
test ! -e "$manifest"
test ! -e "$dest/rndstack-start"
test -f "$dest/rndstack-personal/mine"
echo '安装、更新、卸载及冲突保护通过'
