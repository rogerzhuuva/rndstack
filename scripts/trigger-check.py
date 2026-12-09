#!/usr/bin/env python3
"""检验技能的 description 能不能被正确触发。检验表是 scripts/triggers.txt。

用法：
  scripts/trigger-check.py
      只做静态检查（CI 跑）：每个技能至少两句；期望的技能都存在，且不是草稿或灰格（它们不安装，触发不了）。
  scripts/trigger-check.py --run [--model <模型>] [--only <技能>]
      真跑一遍：每句话起一个无界面的 Claude Code（claude -p），只加载本仓库这个插件，最多一轮，
      看它第一步调用的是不是期望的技能。要本机装了 Claude Code 并已登录；会产生用量（每句一次调用）。
      不改任何文件。有没命中的就以非零状态退出。

只用 Python 标准库。
"""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "scripts" / "triggers.txt"
MIN_PER_SKILL = 2


def read_cases():
    cases = []
    for n, raw in enumerate(DATA.read_text(encoding="utf-8").splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        skill, sep, said = (p.strip() for p in line.partition(" | "))
        if not sep or not said:
            raise SystemExit(f"{DATA.name} 第 {n} 行：要写成“技能 | 用户的一句话”")
        cases.append((n, skill, said))
    return cases


def check_static(cases):
    skills = sorted(d.name for d in (ROOT / "skills").iterdir() if (d / "SKILL.md").is_file())
    drafts = {d.name for d in (ROOT / "drafts").iterdir() if (d / "SKILL.md").is_file()} if (ROOT / "drafts").is_dir() else set()
    problems = []
    for n, skill, _ in cases:
        if skill == "-":
            continue
        if skill in drafts:
            problems.append(f"{DATA.name} 第 {n} 行：{skill} 是草稿，不安装，触发不了；转正后再加")
        elif skill not in skills:
            problems.append(f"{DATA.name} 第 {n} 行：没有 {skill} 这个技能")
    for s in skills:
        k = sum(1 for _, skill, _ in cases if skill == s)
        if k < MIN_PER_SKILL:
            problems.append(f"{DATA.name}：{s} 只有 {k} 句，至少要 {MIN_PER_SKILL} 句（一句贴近 description，一句换个说法）")
    return problems


def first_skill(said, model):
    """跑一次 claude -p，返回它调用的第一个技能名（没调用就是 None）和出错信息。"""
    cmd = ["claude", "-p", said, "--plugin-dir", str(ROOT), "--output-format", "stream-json", "--verbose", "--max-turns", "1"]
    if model:
        cmd += ["--model", model]
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, timeout=300, stdin=subprocess.DEVNULL).stdout
    except FileNotFoundError:
        raise SystemExit("找不到 claude 命令：--run 要本机装了 Claude Code")
    except subprocess.TimeoutExpired:
        return None, "超时"
    for line in out.splitlines():
        try:
            d = json.loads(line)
        except ValueError:
            continue
        if d.get("type") == "assistant":
            for c in d["message"]["content"]:
                if c.get("type") == "tool_use" and c.get("name") == "Skill":
                    return c["input"].get("skill") or c["input"].get("command"), ""
        if d.get("type") == "result" and d.get("is_error"):
            return None, str(d.get("result"))[:120]
        if d.get("type") == "result" and "Authentication" in str(d.get("result")):
            return None, "Claude Code 没有登录"
    return None, ""


def run(cases, model, only):
    misses = 0
    for n, skill, said in cases:
        if only and skill != only:
            continue
        got, err = first_skill(said, model)
        if "Authentication" in err or "没有登录" in err:
            raise SystemExit("Claude Code 没有登录，--run 跑不了。先在本机登录再试")
        want = None if skill == "-" else f"rndstack:{skill}"
        got_rnd = got if got and got.lstrip("/").startswith("rndstack:") else None
        ok = (got_rnd or None) == want
        misses += not ok
        mark = "命中" if ok else "没命中"
        print(f"{mark}  第 {n} 行  期望 {want or '不触发'}，实际 {got or '没调用技能'}{('（' + err + '）') if err else ''}  ← {said}")
    print(f"共 {sum(1 for c in cases if not only or c[1] == only)} 句，没命中 {misses} 句")
    return 1 if misses else 0


def main(argv):
    cases = read_cases()
    problems = check_static(cases)
    if problems:
        print("\n".join(problems), file=sys.stderr)
        return 1
    if not argv:
        print(f"触发检验表：{len(cases)} 句，每个技能至少 {MIN_PER_SKILL} 句。真跑一遍用 --run。")
        return 0
    if argv[0] != "--run":
        print(__doc__.strip(), file=sys.stderr)
        return 2
    model = argv[argv.index("--model") + 1] if "--model" in argv else None
    only = argv[argv.index("--only") + 1] if "--only" in argv else None
    return run(cases, model, only)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
