#!/bin/sh
# 离线包的打包和安装测试。全程在临时目录里，用假的 gstack、pstack、claude、bun，不访问网络，不读写本机的技能目录。
set -eu
root=$(cd "$(dirname "$0")/.." && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "${tmp:?}"' EXIT
H="$tmp/home"; mkdir -p "$H" "$tmp/bin" "$tmp/gstack/bin" "$tmp/gstack/node_modules" "$tmp/gstack/test" \
  "$tmp/pstack/.claude-plugin" "$tmp/pstack/harness/pstack/claude-code/.claude-plugin"
calls="$tmp/calls"; : > "$calls"

# 假的上游
echo 9.9.9 > "$tmp/gstack/VERSION"
printf '%s\n' '#!/bin/sh' "echo \"setup \$*\" >> '$calls'" > "$tmp/gstack/setup"
printf '%s\n' '#!/bin/sh' "echo \"gstack-config \$*\" >> '$calls'" > "$tmp/gstack/bin/gstack-config"
chmod +x "$tmp/gstack/setup" "$tmp/gstack/bin/gstack-config"
echo '{"name":"cursor-plugins","plugins":[{"name":"pstack","source":"./harness/pstack/claude-code"}]}' > "$tmp/pstack/.claude-plugin/marketplace.json"
echo '{"name": "pstack", "version": "1.2.3"}' > "$tmp/pstack/harness/pstack/claude-code/.claude-plugin/plugin.json"
# 假的 claude、bun：只记下被怎样调用；curl 一旦被调用就算失败（不许联网）
for c in claude bun; do printf '%s\n' '#!/bin/sh' "echo \"$c \$*\" >> '$calls'" > "$tmp/bin/$c"; done
printf '%s\n' '#!/bin/sh' "echo \"curl \$*\" >> '$calls'" 'exit 7' > "$tmp/bin/curl"
chmod +x "$tmp/bin/"*
PATH="$tmp/bin:$PATH"; export PATH

# 结构不对的 pstack 来源要拒绝
mkdir "$tmp/bad"
if sh "$root/scripts/offline-bundle.sh" --no-gstack --pstack "$tmp/bad" "$tmp/out" >/dev/null 2>&1; then
  echo "应拒绝结构不对的 pstack 来源" >&2; exit 1
fi

sh "$root/scripts/offline-bundle.sh" --gstack "$tmp/gstack" --pstack "$tmp/pstack" "$tmp/out" > "$tmp/log"
grep -Fq 'gstack | 9.9.9' "$tmp/log"
grep -Fq 'pstack | 1.2.3' "$tmp/log"
tarball=$(ls "$tmp/out"/rndstack-offline-*.tar.gz)
(cd "$tmp/out" && sha256sum -c "$(basename "$tarball").sha256" >/dev/null)
mkdir "$tmp/x" && tar -xzf "$tarball" -C "$tmp/x"
B="$tmp/x/rndstack-offline"
test -f "$B/install.sh" && test -f "$B/rndstack/AGENTS.md" && test -d "$B/rndstack/drafts"
test ! -e "$B/gstack/test" && test ! -e "$B/rndstack/.git"
# 包里的安装脚本换成工作区里的这一份，测的是当前改动（打包只收已提交的文件）
cp "$root/scripts/offline-install.sh" "$root/scripts/install.sh" "$B/rndstack/scripts/"
cp -R "$root/skills" "$B/rndstack/"

: > "$calls"
mkdir -p "$H/.claude/skills/gstack" && touch "$H/.claude/skills/gstack/old"
HOME="$H" sh "$B/install.sh" --skills-dir "$H/.workbuddy/skills" > "$tmp/log"
O="$H/.claude/rndstack-offline"
test -f "$O/rndstack/.claude-plugin/plugin.json" && test -f "$O/pstack-backup/.claude-plugin/marketplace.json"
grep -Fq "$O" "$H/.claude/rndstack/offline"
grep -Fxq "claude plugin marketplace add $O/rndstack" "$calls"
grep -Fxq "claude plugin install rndstack@rndstack" "$calls"
grep -Fxq "claude plugin marketplace add $O/pstack-backup" "$calls"
grep -Fxq "claude plugin install pstack@cursor-plugins" "$calls"
grep -q '^setup --no-browser' "$calls"
grep -Fxq "gstack-config set auto_upgrade false" "$calls"
grep -Fxq "gstack-config set update_check false" "$calls"
grep -Fxq "gstack-config set telemetry off" "$calls"
test -f "$H/.claude/skills/gstack/VERSION" && test -f "$H/.claude/skills/gstack.before-offline/old"
test -f "$H/.workbuddy/skills/rndstack-start/SKILL.md"
grep -Fq "$O/rndstack/AGENTS.md" "$H/.workbuddy/skills/rndstack-start/SKILL.md"
! grep -q '^curl' "$calls"

# 再跑一次是升级：不报错，位置不变
HOME="$H" sh "$B/install.sh" --no-gstack > "$tmp/log"
test -f "$O/BUNDLE.txt" && test ! -e "$O.new" && test ! -e "$O.old"

# 内网模式下自动更新只记一行，不调用 claude，也不去动 gstack 的配置
: > "$calls"
HOME="$H" sh "$root/scripts/auto-update.sh" --force
grep -q '内网模式' "$H/.claude/rndstack/update.log"
test ! -s "$calls"
# 没装离线包时用环境变量也能进内网模式
mkdir "$tmp/h2"
HOME="$tmp/h2" RNDSTACK_OFFLINE=1 sh "$root/scripts/auto-update.sh" --force
grep -q '内网模式' "$tmp/h2/.claude/rndstack/update.log"
test ! -s "$calls"
echo "离线包测试通过"
