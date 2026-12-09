#!/usr/bin/env python3
"""核对 RnDStack 点名的 gstack、pstack 技能。

登记表是 scripts/external-skills.txt。

用法：
  scripts/external-skills.py
      只查本仓库：正文里点到的外部技能都登记了；登记的每个技能在 AGENTS.md 的对照表里有手工做法；
      云端安装脚本装的包盖住了登记表用到的包；没有再出现已改名的旧写法。
  scripts/external-skills.py --upstream <gstack 检出目录> <pstack 目录>
      再查上游：登记的名字在上游还存在，gstack 技能所属的包没有变。
      pstack 目录是 cursor/plugins 检出里的 pstack/。

有问题时逐条列出并以非零状态退出。只用 Python 标准库。
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "scripts" / "external-skills.txt"
TICK = re.compile(r"`([^`\n]+)`")
SLASH = re.compile(r"^/([a-z][a-z0-9-]*)(?::([a-z][a-z0-9-]*))?$")
# 行内出现的斜杠命令里，不属于 gstack、pstack 的那几个
NOT_EXTERNAL = {"plugin", "add-plugin"}


def read_manifest():
    gstack, pstack, stale = {}, set(), {}
    for n, raw in enumerate(DATA.read_text(encoding="utf-8").splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        parts = [p.strip() for p in line.split(" | ")]
        if parts[0] == "gstack" and len(parts) == 3:
            gstack[parts[1]] = parts[2]
        elif parts[0] == "pstack" and len(parts) == 2:
            pstack.add(parts[1])
        elif parts[0] == "stale" and len(parts) == 3:
            stale[parts[1]] = parts[2]
        else:
            raise SystemExit(f"{DATA.name} 第 {n} 行看不懂：{raw}")
    return gstack, pstack, stale


def docs():
    files = [ROOT / "README.md", ROOT / "AGENTS.md"]
    files += sorted((ROOT / "skills").glob("*/*.md")) + sorted((ROOT / "drafts").glob("*/SKILL.md"))
    for f in files:
        yield f.relative_to(ROOT), f.read_text(encoding="utf-8")


def check_local(gstack, pstack, stale):
    problems = []
    for rel, text in docs():
        for n, line in enumerate(text.splitlines(), 1):
            for token in TICK.findall(line):
                if token in stale:
                    problems.append(f"{rel}:{n}：`{token}` 已改名，写成 `{stale[token]}`")
                    continue
                m = SLASH.match(token)
                if not m:
                    continue
                head, tail = m.groups()
                if head == "rndstack" or head.startswith("rndstack-") or head in NOT_EXTERNAL:
                    continue
                if head == "pstack":
                    if tail not in pstack:
                        problems.append(f"{rel}:{n}：pstack `{tail}` 没有登记在 {DATA.name}")
                elif tail is None and head not in gstack:
                    problems.append(f"{rel}:{n}：`/{head}` 没有登记在 {DATA.name}（gstack 技能要登记）")
    agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    table = "\n".join(l for l in agents.splitlines() if l.startswith("|"))
    for name in gstack:
        if f"`/{name}`" not in table:
            problems.append(f"AGENTS.md 的对照表里没有 gstack `/{name}` 的手工做法")
    for name in pstack:
        if f"`{name}`" not in table:
            problems.append(f"AGENTS.md 的对照表里没有 pstack `{name}` 的手工做法")
    setup = (ROOT / "skills" / "cloud-setup" / "SKILL.md").read_text(encoding="utf-8")
    m = re.search(r"--pack[ =]([a-z,-]+)", setup)
    installed = set(m.group(1).split(",")) if m else set()
    need = set(gstack.values()) - {"core"}
    if "full" not in installed and need - installed:
        problems.append(
            "skills/cloud-setup/SKILL.md 的安装脚本没有装这些包：" + "、".join(sorted(need - installed))
        )
    return problems


def front_name(skill_md):
    m = re.search(r"^name:\s*(\S+)\s*$", skill_md.read_text(encoding="utf-8").split("\n---", 1)[0], re.M)
    return m.group(1) if m else None


def check_upstream(gstack, pstack, gdir, pdir):
    problems = []
    packs_file = gdir / "packs" / "skill-packs.json"
    if not packs_file.is_file() or not (pdir / "skills").is_dir():
        return [f"上游目录不对：要有 {packs_file} 和 {pdir / 'skills'}"]
    packs = json.loads(packs_file.read_text(encoding="utf-8"))["packs"]
    where = {}  # 斜杠后面的名字 -> 包
    for pack, body in packs.items():
        for d in body.get("skills", []):
            f = gdir / d / "SKILL.md"
            if f.is_file():
                where[front_name(f) or d] = pack
    for name, pack in gstack.items():
        if name not in where:
            problems.append(f"gstack 里找不到 `/{name}`：可能已改名或删除")
        elif where[name] != pack:
            problems.append(f"gstack `/{name}` 现在在 {where[name]} 包，登记的是 {pack}")
    have = {d.name for d in (pdir / "skills").iterdir() if (d / "SKILL.md").is_file()}
    for name in sorted(pstack - have):
        problems.append(f"pstack 里找不到 `{name}`：可能已改名或删除")
    return problems


def main(argv):
    gstack, pstack, stale = read_manifest()
    problems = check_local(gstack, pstack, stale)
    if argv[:1] == ["--upstream"] and len(argv) == 3:
        problems += check_upstream(gstack, pstack, Path(argv[1]), Path(argv[2]))
    elif argv:
        raise SystemExit(__doc__)
    for p in problems:
        print(p, file=sys.stderr)
    if problems:
        return 1
    print(f"外部技能：gstack {len(gstack)} 个，pstack {len(pstack)} 个，都对得上。")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
