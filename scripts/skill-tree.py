#!/usr/bin/env python3
"""生成 RnDStack 技能树，写进三个文件的标记之间。

技能从 skills/*/SKILL.md 的开头读出；分组和一句话说明只在 scripts/skill-tree.txt 里；
每个技能的线条图标在 docs/icons/<技能名>.svg，画法见 docs/icons/README.md。
介绍页里的图标由本脚本内联进去，README 的技能表引用图标文件。

用法：
  scripts/skill-tree.py          重写 README.md、docs/index.html、skills/start/SKILL.md 里的技能树，
                                 生成技能树图 docs/skill-tree.svg（README 引用），并填好页面里的图标位
  scripts/skill-tree.py --check  只检查，有任何一处过期就以非零状态退出

技能总数超过上限（66）、有技能缺图标或图标不合画法时，两种用法都失败。只用 Python 标准库。
"""
import html
import re
import sys
from pathlib import Path

CAP = 66
NEAR = 60  # 到这个数就提醒：先合并或替换，不再新增
ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "scripts" / "skill-tree.txt"
REPO_URL = "https://github.com/rogerzhuuva/rndstack/blob/main/skills"
MARK = re.compile(r"^([ \t]*)<!-- skill-tree:start[^\n]*-->\n.*?^[ \t]*<!-- skill-tree:end -->", re.S | re.M)
START = "<!-- skill-tree:start（由 scripts/skill-tree.py 生成，不要手改；分组改 scripts/skill-tree.txt） -->\n"
END = "<!-- skill-tree:end -->"


ICONS = ROOT / "docs" / "icons"
# 每个图标文件必须以这两行开头，保证粗细、圆角、颜色一致（见 docs/icons/README.md）
ICON_HEAD = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48" width="48" height="48" fill="none" '
    'stroke="#C15F3C" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round">\n'
    "<style>.ac{fill:#C15F3C;fill-opacity:.22;stroke:none}</style>\n"
)
ICON_TAGS = {"path", "circle", "ellipse", "rect", "line", "polyline", "polygon"}
ICON_ATTRS = {"d", "cx", "cy", "r", "rx", "ry", "x", "y", "width", "height", "x1", "y1", "x2", "y2", "points", "class", "transform"}


class Problem(Exception):
    pass


def read_icon(skill):
    """返回图标的内部图形（去掉外层 svg 和 style），同时核对画法。"""
    f = ICONS / f"{skill}.svg"
    rel = f.relative_to(ROOT)
    how = "画法和模板见 docs/icons/README.md"
    if not f.is_file():
        raise Problem(f"技能 {skill} 没有图标：新建 {rel}。{how}")
    text = f.read_text(encoding="utf-8")
    if not text.startswith(ICON_HEAD) or not text.rstrip().endswith("</svg>"):
        raise Problem(f"{rel}：开头两行要和模板一字不差（48×48、线宽 1.75、圆头），结尾是 </svg>。{how}")
    body = text[len(ICON_HEAD):].rstrip()[: -len("</svg>")].strip()
    for tag, attrs in re.findall(r"<\s*([a-zA-Z]+)([^>]*)>", body):
        if tag not in ICON_TAGS:
            raise Problem(f"{rel}：只能用 path、circle、ellipse、rect、line、polyline、polygon，不能用 <{tag}>。{how}")
        for name, value in re.findall(r'([a-zA-Z-:]+)="([^"]*)"', attrs):
            if name not in ICON_ATTRS:
                raise Problem(f"{rel}：<{tag}> 上不能写 {name}，颜色和线宽统一由外层定。{how}")
            if name == "class" and value != "ac":
                raise Problem(f"{rel}：class 只能是 ac（点缀色块）。{how}")
    n_ac = body.count('class="ac"')
    if n_ac != 1:
        raise Problem(f"{rel}：要有且只有一个 class=\"ac\" 的点缀色块，现在有 {n_ac} 个。{how}")
    return " ".join(line.strip() for line in body.splitlines() if line.strip())


def read_skills():
    """返回 skills/ 下每个技能的名称，同时核对开头的 name 和 description。"""
    names = []
    for d in sorted((ROOT / "skills").iterdir()):
        f = d / "SKILL.md"
        if not f.is_file():
            continue
        text = f.read_text(encoding="utf-8")
        m = re.match(r"---\n(.*?)\n---\n", text, re.S)
        if not m:
            raise Problem(f"{f.relative_to(ROOT)}：开头没有 --- 包起来的说明段")
        meta = dict(
            (k.strip(), v.strip())
            for k, _, v in (line.partition(":") for line in m.group(1).splitlines())
            if _
        )
        if meta.get("name") != d.name:
            raise Problem(f"{f.relative_to(ROOT)}：name 是 {meta.get('name')!r}，应当等于目录名 {d.name!r}")
        if not meta.get("description"):
            raise Problem(f"{f.relative_to(ROOT)}：缺 description")
        names.append(d.name)
    return names


def read_groups(names):
    """读分组文件，返回 [(组名, 附注, [(技能名, 说明), ...]), ...]。"""
    groups, order, seen = {}, [], {}
    for n, raw in enumerate(DATA.read_text(encoding="utf-8").splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        parts = [p.strip() for p in line.split("|")]
        where = f"{DATA.relative_to(ROOT)} 第 {n} 行"
        if len(parts) != 4 or parts[0] not in ("group", "skill"):
            raise Problem(f"{where}：要写成“group | 组标识 | 组名 | 附注”或“skill | 组标识 | 技能名 | 说明”")
        kind, gid, name, note = parts
        if kind == "group":
            if gid in groups:
                raise Problem(f"{where}：组 {gid} 重复")
            groups[gid] = (name, note, [])
            order.append(gid)
        else:
            if gid not in groups:
                raise Problem(f"{where}：没有 {gid} 这个组（组要写在技能前面）")
            if name in seen:
                raise Problem(f"{where}：技能 {name} 已经在第 {seen[name]} 行出现过")
            if not note:
                raise Problem(f"{where}：技能 {name} 缺一句话说明")
            seen[name] = n
            groups[gid][2].append((name, note))
    missing = sorted(set(names) - set(seen))
    extra = sorted(set(seen) - set(names))
    if missing:
        raise Problem(f"{DATA.relative_to(ROOT)} 里没有这些技能：{'、'.join(missing)}。给每个加一行 skill")
    if extra:
        raise Problem(f"{DATA.relative_to(ROOT)} 里这些技能在 skills/ 下找不到：{'、'.join(extra)}。删掉或改名")
    for gid in order:
        name, note, skills = groups[gid]
        if not skills and not note:
            raise Problem(f"{DATA.relative_to(ROOT)}：组 {name} 没有技能，附注里要写这一阶段用什么")
    return [groups[g] for g in order]


def text_tree(groups, count):
    out = [f"RnDStack 技能树  {count}/{CAP}"]
    for i, (name, note, skills) in enumerate(groups):
        last = i == len(groups) - 1
        out.append(f"{'└─' if last else '├─'} {name}" + (f"（{note}）" if note else ""))
        pad = "   " if last else "│  "
        for j, (skill, _) in enumerate(skills):
            out.append(f"{pad}{'└─' if j == len(skills) - 1 else '├─'} {skill}")
    return "```text\n" + "\n".join(out) + "\n```\n"


def mermaid(groups, count):
    def q(s):
        return s.replace('"', "#quot;")

    out = ["```mermaid", "flowchart LR", f'  root(["RnDStack 技能树<br/>{count}/{CAP}"])']
    for i, (name, note, skills) in enumerate(groups):
        label = q(name) + (f"<br/>{q(note)}" if note else "")
        out.append(f'  root --> g{i}["{label}"]')
        for skill, _ in skills:
            out.append(f'  g{i} --> s_{skill.replace("-", "_")}(["{skill}"])')
    out.append("```")
    return "\n".join(out) + "\n"


def _width(text, size):
    """估算一行字的宽度：汉字按一个字号，其余按 0.56 个字号。"""
    return sum(size if ord(c) > 0x2E80 else size * 0.56 for c in text)


def _wrap(text, size, limit, lines=2):
    """按“、；，”和空格断行，不把英文词拆开。"""
    tokens = re.findall(r"[^、；，\s]+[、；，]?\s*|\s+", text)
    out, cur = [], ""
    for t in tokens:
        if cur and _width(cur + t.rstrip(), size) > limit:
            out.append(cur.rstrip())
            cur = t
        else:
            cur += t
    out.append(cur.rstrip())
    if len(out) > lines:
        out = out[:lines]
        out[-1] = out[-1] + "…"
    return out


def _short(blurb, n=17):
    first = re.split(r"[：，；]", blurb)[0]
    return first if len(first) <= n else first[: n - 1] + "…"


def tree_svg(groups, count, icons, standalone):
    """技能树图：根、阶段、技能三列，技能前面是它的图标。

    standalone=True 时写成独立文件（docs/skill-tree.svg，README 引用），颜色写死在里面；
    否则内联进介绍页，颜色跟页面的 CSS 变量走（.tree 的样式）。
    """
    e = html.escape
    W, ROW, GAP, TOP = 980, 54, 18, 40
    GX, SX = 250, 600  # 阶段列、技能列的左边
    rows, y = [], TOP
    for name, note, skills in groups:
        lines = _wrap(note, 12.5, 270) if note else []
        h = max(len(skills), 1) * ROW
        h = max(h, 30 + 18 * len(lines) + 8)
        rows.append((y, h, name, lines, skills))
        y += h + GAP
    H = y - GAP + TOP
    ry = H / 2
    out = []
    if standalone:
        out.append(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H:.0f}" width="{W}" height="{H:.0f}" '
            f'font-family="ui-sans-serif, system-ui, -apple-system, \'PingFang SC\', \'Hiragino Sans GB\', \'Microsoft YaHei\', \'Noto Sans CJK SC\', sans-serif">'
        )
        out.append(
            "<style>.bg{fill:#faf9f5}.ln{fill:none;stroke:#cfc9b8;stroke-width:1.4}.ink{fill:#141413}.mute{fill:#8a887f}"
            ".clay{fill:#c96442}.card{fill:#f0eee6}.ico{fill:none;stroke:#141413;stroke-width:1.75;stroke-linecap:round;stroke-linejoin:round}"
            ".ico .ac{fill:#c96442;fill-opacity:.24;stroke:none}.serif{font-family:'Iowan Old Style',Palatino,'Songti SC','Noto Serif CJK SC',Georgia,serif}"
            ".mono{font-family:ui-monospace,'SF Mono',Menlo,Consolas,monospace}"
            "@media (prefers-color-scheme: dark){.bg{fill:#262624}.ln{stroke:#4a4944}.ink{fill:#f5f4ed}.mute{fill:#8f8d85}"
            ".clay{fill:#d97757}.card{fill:#30302e}.ico{stroke:#f5f4ed}.ico .ac{fill:#d97757}}</style>"
        )
        out.append(f'<rect class="bg" width="{W}" height="{H:.0f}" rx="18"/>')
    else:
        out.append(f'<svg class="tree" viewBox="0 0 {W} {H:.0f}" role="img" aria-label="RnDStack 技能树，{count}/{CAP} 个技能">')
    # 根
    out.append(f'<rect class="card" x="28" y="{ry - 46:.0f}" width="168" height="92" rx="14"/>')
    out.append(f'<text class="ink serif" x="48" y="{ry - 12:.0f}" font-size="20">RnDStack</text>')
    out.append(f'<text class="mute" x="48" y="{ry + 12:.0f}" font-size="13">技能树</text>')
    out.append(f'<text class="clay serif" x="48" y="{ry + 34:.0f}" font-size="18">{count}<tspan class="mute" font-size="13">/{CAP}</tspan></text>')
    for gy, h, name, lines, skills in rows:
        cy = gy + h / 2
        top = cy - (24 + 18 * len(lines)) / 2
        out.append(f'<path class="ln" d="M196 {ry:.1f}C{(196 + GX) / 2 - 10} {ry:.1f} {(196 + GX) / 2 - 10} {top + 14:.1f} {GX - 12} {top + 14:.1f}"/>')
        out.append(f'<text class="ink serif" x="{GX}" y="{top + 20:.1f}" font-size="18">{e(name)}</text>')
        for k, line in enumerate(lines):
            out.append(f'<text class="mute" x="{GX}" y="{top + 42 + 18 * k:.1f}" font-size="12.5">{e(line)}</text>')
        if not skills:
            out.append(f'<text class="mute" x="{SX}" y="{top + 20:.1f}" font-size="13">直接用外部技能，不另加</text>')
        x0 = GX + 290  # 连线从附注列右边出发，不压住附注
        if skills:
            out.append(f'<path class="ln" d="M{GX + 18 + _width(name, 18):.0f} {top + 14:.1f}H{x0}"/>')
        for j, (skill, blurb) in enumerate(skills):
            sy = gy + j * ROW + ROW / 2
            out.append(f'<path class="ln" d="M{x0:.0f} {top + 14:.1f}C{(x0 + SX) / 2:.0f} {top + 14:.1f} {(x0 + SX) / 2:.0f} {sy:.1f} {SX - 10} {sy:.1f}"/>')
            out.append(f'<svg class="ico" x="{SX}" y="{sy - 20:.1f}" width="40" height="40" viewBox="0 0 48 48">{icons[skill]}</svg>')
            out.append(f'<text class="ink mono" x="{SX + 52}" y="{sy - 2:.1f}" font-size="14.5">{skill}</text>')
            out.append(f'<text class="mute" x="{SX + 52}" y="{sy + 17:.1f}" font-size="12.5">{e(_short(blurb))}</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"


def readme_block(groups, count):
    rows = ["| | 技能 | 归属 | 作用 |", "|---|---|---|---|"]
    for name, _, skills in groups:
        for skill, blurb in skills:
            rows.append(
                f'| <img src="docs/icons/{skill}.svg" width="28" height="28" alt=""> '
                f"| `/rndstack:{skill}` | {name} | {blurb.replace('|', '&#124;')} |"
            )
    return (
        f"当前 **{count}/{CAP}** 个技能（上限 {CAP} 个，规则见 `skills/distill/SKILL.md`）。"
        "中间一列是阶段或用途，小字是这一阶段用到的 gstack、pstack 技能；右边一列是技能和它的图标。\n\n"
        + f'<img src="docs/skill-tree.svg" width="100%" alt="RnDStack 技能树，{count}/{CAP} 个技能">\n\n'
        + "<details><summary>文字版（Mermaid）</summary>\n\n"
        + mermaid(groups, count)
        + "\n</details>\n\n"
        + "\n".join(rows)
        + "\n"
    )


def html_block(groups, count, icons):
    e = html.escape
    out = [
        f'    <p class="tree-count"><b>{count}</b>/{CAP}<span>个技能，上限 {CAP} 个</span></p>',
        '    <figure class="tree-fig">',
        tree_svg(groups, count, icons, False).rstrip("\n"),
        "    </figure>",
        '    <div class="groups">',
    ]
    for name, note, skills in groups:
        out.append('      <div class="group">')
        out.append(f"        <h3>{e(name)}" + (f"<small>{e(note)}</small>" if note else "") + "</h3>")
        out.append('        <div class="skills">')
        if not skills:
            out.append(f'          <p class="none">这一阶段直接用 {e(note)}，RnDStack 不另加技能。</p>')
        for skill, blurb in skills:
            out.append(
                f'          <a class="skill" href="{REPO_URL}/{skill}/SKILL.md">'
                f'<svg class="ico" viewBox="0 0 48 48" aria-hidden="true">{icons[skill]}</svg>'
                f"<div><b>{skill}</b><p>{e(blurb)}。</p></div></a>"
            )
        out.append("        </div>")
        out.append("      </div>")
    out.append("    </div>")
    return "\n".join(out) + "\n"


SLOT = re.compile(r'<svg class="ico" data-skill="([a-z0-9-]+)" viewBox="0 0 48 48" aria-hidden="true">.*?</svg>', re.S)


def fill_slots(text, icons, rel):
    """把页面里技能树之外写着 data-skill 的图标位填上对应技能的图标（流程图等处）。"""
    def sub(m):
        if m.group(1) not in icons:
            raise Problem(f"{rel}：图标位 data-skill=\"{m.group(1)}\" 不是现有的技能")
        return f'<svg class="ico" data-skill="{m.group(1)}" viewBox="0 0 48 48" aria-hidden="true">{icons[m.group(1)]}</svg>'
    return SLOT.sub(sub, text)


def main(argv):
    if argv not in ([], ["--check"]):
        print(__doc__.strip(), file=sys.stderr)
        return 2
    check = bool(argv)
    try:
        names = read_skills()
        groups = read_groups(names)
        icons = {n: read_icon(n) for n in names}
        strays = sorted(f.stem for f in ICONS.glob("*.svg") if f.stem not in icons)
        if strays:
            raise Problem(f"docs/icons 里这些图标没有对应的技能：{'、'.join(strays)}。技能删掉或改名时图标跟着删或改名")
    except Problem as p:
        print(f"技能树：{p}", file=sys.stderr)
        return 2
    count = len(names)
    if count > CAP:
        print(f"技能树：现在有 {count} 个技能，超过上限 {CAP}。并入现有技能或替换掉一个用处小的，不要新增。", file=sys.stderr)
        return 2
    if count >= NEAR:
        print(f"技能树：{count}/{CAP}，接近上限。再加之前先合并或替换。", file=sys.stderr)

    targets = [
        ("README.md", readme_block(groups, count)),
        ("docs/index.html", html_block(groups, count, icons)),
        ("skills/start/SKILL.md", text_tree(groups, count)),
    ]
    stale = []
    svg_path = ROOT / "docs" / "skill-tree.svg"
    svg_new = tree_svg(groups, count, icons, True)
    if not svg_path.is_file() or svg_path.read_text(encoding="utf-8") != svg_new:
        stale.append("docs/skill-tree.svg")
        if not check:
            svg_path.write_text(svg_new, encoding="utf-8")
    for rel, block in targets:
        path = ROOT / rel
        old = path.read_text(encoding="utf-8") if path.is_file() else ""
        if len(MARK.findall(old)) != 1:
            print(f"技能树：{rel} 里要有且只有一对 <!-- skill-tree:start --> 和 <!-- skill-tree:end --> 标记", file=sys.stderr)
            return 2
        new = MARK.sub(lambda m: m.group(1) + START + block + m.group(1) + END, old)
        if rel == "docs/index.html":
            try:
                new = fill_slots(new, icons, rel)
            except Problem as p:
                print(f"技能树：{p}", file=sys.stderr)
                return 2
        if new != old:
            stale.append(rel)
            if not check:
                path.write_text(new, encoding="utf-8")
    if check and stale:
        print(f"技能树过期：{'、'.join(stale)}。运行 scripts/skill-tree.py 重新生成后提交。", file=sys.stderr)
        return 1
    print(f"技能树：{count}/{CAP}，" + ("四个文件都是最新的" if not stale else f"已更新 {'、'.join(stale)}"))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
