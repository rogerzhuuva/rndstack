#!/usr/bin/env python3
"""生成 RnDStack 技能树，写进各文件的标记之间。

技能从 skills/*/SKILL.md 的开头读出；分支、层、阶段、前置、连招、灰格只在 scripts/skill-tree.txt 里；
每个技能的线条图标在 docs/icons/<技能名>.svg，画法见 docs/icons/README.md。

生成和核对的东西：
  README.md、docs/index.html 里 skill-tree 标记之间的技能树；skills/start/SKILL.md 里的一行概况和连招清单；
  skills/start/skill-tree.md（整棵文字版技能树，用户要看时 start 才输出）；
  docs/skill-tree.svg（分支 × 层的网格图，README 引用，介绍页内联）；
  每个 skills/*/SKILL.md 和 drafts/*/SKILL.md 末尾 skill-links 标记之间的"在技能树里的位置"（前置、后续、协同、连招）；
  README.md、AGENTS.md、docs/index.html 里 skill-count 标记之间的技能数；介绍页顶栏的版本号（跟 plugin.json）；
  介绍页里写着 data-skill 的图标位。

用法：
  scripts/skill-tree.py          重新生成以上各处
  scripts/skill-tree.py --check  只检查，有任何一处过期或数据有错就以非零状态退出

以下情况两种用法都失败：技能加灰格超过上限（66）；有技能缺图标或图标不合画法；skill-tree.txt 里的关系
指向不存在的技能、前置成环、层的顺序不对、技能或草稿硬依赖灰格；技能正文里的 rndstack:<名> 指向不存在的技能；
description 太长；SKILL.md 正文太长（只在特定情况下用的规则挪进同目录的参考文件）。
只用 Python 标准库。
"""
import html
import json
import re
import sys
from pathlib import Path

CAP = 66
NEAR = 60  # 到这个数就提醒：先合并或替换，不再新增
DESC_PREFIX = "RnD："  # 每个 description 的开头：用户在技能列表里一眼认出这是 RnDStack 的技能
DESC_MAX = 200  # description 的字数上限：技能多了，平台会截掉或丢掉太长的描述
DRAFT_MARK = "草稿：未经实战"  # 每个草稿开头都要有这句
BODY_MAX = 12000  # SKILL.md 去掉末尾生成块后的字节数上限：每次调用都整篇读进来，只在特定情况下用的规则放参考文件
ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "scripts" / "skill-tree.txt"
EXTERNAL = ROOT / "scripts" / "external-skills.txt"
REPO_URL = "https://github.com/rogerzhuuva/rndstack/blob/main/skills"
DRAFT_URL = "https://github.com/rogerzhuuva/rndstack/blob/main/drafts"
TIERS = {"T0": "入口", "T1": "被动", "T2": "主动", "T3": "进阶"}
KIND_WORD = {"slot": "灰格", "draft": "草稿"}
TIER_NOTE = {
    "T1": "无硬前置，各阶段常驻",
    "T2": "要一个阶段产物才解锁",
    "T3": "要前一招的产物，收束一套连招",
}


def marker(tag, how):
    start = f"<!-- {tag}:start（由 scripts/skill-tree.py 生成，不要手改；{how}） -->\n"
    end = f"<!-- {tag}:end -->"
    pat = re.compile(r"^([ \t]*)<!-- " + tag + r":start[^\n]*-->\n.*?^[ \t]*<!-- " + tag + r":end -->", re.S | re.M)
    return pat, start, end


TREE = marker("skill-tree", "分组改 scripts/skill-tree.txt")
LINKS = marker("skill-links", "关系改 scripts/skill-tree.txt")
COUNT = re.compile(r"<!-- skill-count -->\d+<!-- /skill-count -->")
REF = re.compile(r"rndstack:([a-z][a-z0-9-]*)")
BRAND = re.compile(r"RnDStack <small>[0-9.]+</small>")  # 介绍页顶栏的版本号，跟 plugin.json 走

ICONS = ROOT / "docs" / "icons"
# 每个图标文件必须以这两行开头，保证粗细、圆角、颜色一致（见 docs/icons/README.md）
ICON_HEAD = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48" width="96" height="96" fill="none" '
    'stroke="#C15F3C" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round">\n'
    "<style>.ac{fill:url(#clay-glaze) #C15F3C;fill-opacity:.72;stroke:none}</style>\n"
)
EFFECTS = (ROOT / "scripts/icon-effects.svg").read_text(encoding="utf-8").strip()
RELIEF = '<g filter="url(#raised-ink)">'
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
    # 独立 SVG 的效果由脚本维护，只有原始线稿参与图形校验。
    if body.startswith("<defs "):
        body = body.partition("</defs>")[2].strip()
    if body.startswith(RELIEF) and body.endswith("</g>"):
        body = body[len(RELIEF):-4].strip()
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
    return body


def read_skills():
    """返回 skills/ 下每个技能的名称，同时核对开头的 name 和 description。"""
    names = []
    for d in sorted((ROOT / "skills").iterdir()):
        f = d / "SKILL.md"
        if not f.is_file():
            continue
        rel = f.relative_to(ROOT)
        text = f.read_text(encoding="utf-8")
        m = re.match(r"---\n(.*?)\n---\n", text, re.S)
        if not m:
            raise Problem(f"{rel}：开头没有 --- 包起来的说明段")
        meta = dict(
            (k.strip(), v.strip())
            for k, _, v in (line.partition(":") for line in m.group(1).splitlines())
            if _
        )
        if meta.get("name") != d.name:
            raise Problem(f"{rel}：name 是 {meta.get('name')!r}，应当等于目录名 {d.name!r}")
        desc = meta.get("description", "")
        if not desc:
            raise Problem(f"{rel}：缺 description")
        if not desc.startswith(DESC_PREFIX):
            raise Problem(
                f"{rel}：description 要以“{DESC_PREFIX}”开头（全角冒号，半角的“: ”在 YAML 里会出错），"
                "用户靠这个前缀在技能列表里认出 RnDStack 的技能"
            )
        if len(desc) > DESC_MAX:
            raise Problem(
                f"{rel}：description 有 {len(desc)} 个字，上限 {DESC_MAX}。技能一多，平台会截掉或整条丢掉长描述；"
                "只留做什么和什么时候用，细节挪进正文"
            )
        body = LINKS[0].sub("", text)
        if len(body.encode("utf-8")) > BODY_MAX:
            raise Problem(
                f"{rel}：正文有 {len(body.encode('utf-8'))} 字节，上限 {BODY_MAX}。每次调用都要整篇读进来；"
                "把只在特定情况下用的规则挪进同目录的参考文件，正文里写清什么情况读哪个文件"
            )
        names.append(d.name)
    return names


def read_drafts():
    """返回 drafts/ 下每个草稿的名称，核对开头的说明段、草稿标记和来源一节。"""
    names = []
    root = ROOT / "drafts"
    if not root.is_dir():
        return names
    for d in sorted(root.iterdir()):
        f = d / "SKILL.md"
        if not f.is_file():
            continue
        rel = f.relative_to(ROOT)
        text = f.read_text(encoding="utf-8")
        m = re.match(r"---\n(.*?)\n---\n", text, re.S)
        if not m:
            raise Problem(f"{rel}：开头没有 --- 包起来的说明段")
        meta = dict((k.strip(), v.strip()) for k, _, v in (line.partition(":") for line in m.group(1).splitlines()) if _)
        if meta.get("name") != d.name:
            raise Problem(f"{rel}：name 是 {meta.get('name')!r}，应当等于目录名 {d.name!r}")
        desc = meta.get("description", "")
        if not desc or len(desc) > DESC_MAX:
            raise Problem(f"{rel}：description 要有，且不超过 {DESC_MAX} 字")
        if not desc.startswith(DESC_PREFIX):
            raise Problem(f"{rel}：description 要以“{DESC_PREFIX}”开头，转正后用户靠它认出 RnDStack 的技能")
        if DRAFT_MARK not in text:
            raise Problem(f"{rel}：草稿开头要写明“{DRAFT_MARK}”，转正前读的人才知道这些规则还没经过实战")
        if "\n## 来源\n" not in text:
            raise Problem(f"{rel}：草稿要有“## 来源”一节，列出每条规则依据的外部资料")
        names.append(d.name)
    return names


def read_external():
    """返回登记过的外部技能：{'/office-hours', 'pstack poteto-mode', ...}。"""
    out = set()
    for raw in EXTERNAL.read_text(encoding="utf-8").splitlines():
        parts = [p.strip() for p in raw.split(" | ")]
        if parts[0] == "gstack" and len(parts) == 3:
            out.add("/" + parts[1])
        elif parts[0] == "pstack" and len(parts) == 2:
            out.add("pstack " + parts[1])
    return out


class Tree:
    """skill-tree.txt 读出来的全部数据。"""

    def __init__(self):
        self.stages = {}  # 阶段号 -> (名称, 附注)
        self.branches = []  # [(标识, 名称, 一句话)]
        self.items = {}  # 名称 -> dict(kind, branch, tier, stage, blurb)
        self.needs = []  # [(后, 前, hard, 产物)]
        self.synergy = []  # [(a, b, 说明)]
        self.combos = []  # [(标识, 名称, 起手, [招式])]

    def skills(self, branch=None, tier=None, kind="skill"):
        return [
            n for n, it in self.items.items()
            if (kind is None or it["kind"] == kind)
            and (branch is None or it["branch"] == branch)
            and (tier is None or it["tier"] == tier)
        ]

    def stage_label(self, sid):
        return self.stages[sid][0] if sid in ("0", "all") else f"{sid} {self.stages[sid][0]}"

    def readiness(self, steps):
        """一套连招的就绪度：(有现成技能的招数, 草稿招数, 灰格招数)。gstack、pstack 的技能算现成。"""
        kinds = [self.items[s]["kind"] if s in self.items else "skill" for s in steps]
        return kinds.count("skill"), kinds.count("draft"), kinds.count("slot")

    def ready_text(self, steps):
        ok, dr, sl = self.readiness(steps)
        extra = "、".join(x for x in (f"草稿 {dr}" if dr else "", f"灰格 {sl}" if sl else "") if x)
        return f"{ok}/{len(steps)} 招有现成技能" + (f"，{extra}" if extra else "")

    def not_ready(self, steps):
        """一半或更多是灰格：start 起手前要先说明并问用户。"""
        return 2 * self.readiness(steps)[2] >= len(steps)


def read_tree(names, external):
    t = Tree()
    rel = DATA.relative_to(ROOT)
    branch_ids = set()
    shapes = {
        "stage": "stage | 阶段号 | 阶段名 | 附注",
        "branch": "branch | 分支标识 | 分支名 | 一句话",
        "skill": "skill | 分支 | 技能名 | 层 | 阶段号 | 一句话",
        "slot": "slot | 分支 | 技能名 | 层 | 阶段号 | 一句话",
        "draft": "draft | 分支 | 技能名 | 层 | 阶段号 | 一句话",
        "needs": "needs | 后一个 | 前一个 | hard 或 soft | 产物",
        "synergy": "synergy | 技能 | 技能 | 说明",
        "combo": "combo | 标识 | 名称 | 起手条件 | 招式 > 招式 > …",
    }
    width = {"stage": 4, "branch": 4, "skill": 6, "slot": 6, "draft": 6, "needs": 5, "synergy": 4, "combo": 5}
    lines = DATA.read_text(encoding="utf-8").splitlines()
    for n, raw in enumerate(lines, 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        parts = [p.strip() for p in line.split(" | ")]
        if line.endswith(" |"):  # 最后一栏为空
            parts = [p.strip() for p in line[:-2].split(" | ")] + [""]
        where = f"{rel} 第 {n} 行"
        kind = parts[0]
        if kind not in shapes:
            raise Problem(f"{where}：不认识的行类型 {kind!r}，只能是 {'、'.join(shapes)}")
        if len(parts) != width[kind]:
            raise Problem(f"{where}：要写成“{shapes[kind]}”")
        if kind == "stage":
            _, sid, name, note = parts
            if sid not in [str(i) for i in range(9)] + ["all"]:
                raise Problem(f"{where}：阶段号只能是 0 到 8 或 all")
            t.stages[sid] = (name, note)
        elif kind == "branch":
            _, bid, name, note = parts
            if bid in branch_ids:
                raise Problem(f"{where}：分支 {bid} 重复")
            branch_ids.add(bid)
            t.branches.append((bid, name, note))
        elif kind in ("skill", "slot", "draft"):
            _, bid, name, tier, sid, blurb = parts
            if bid not in branch_ids:
                raise Problem(f"{where}：没有 {bid} 这个分支（分支要写在技能前面）")
            if name in t.items:
                raise Problem(f"{where}：{name} 重复出现")
            if tier not in TIERS:
                raise Problem(f"{where}：层只能是 {'、'.join(TIERS)}")
            if sid not in t.stages:
                raise Problem(f"{where}：没有阶段 {sid}（阶段要写在技能前面）")
            if not blurb:
                raise Problem(f"{where}：{name} 缺一句话说明")
            if tier == "T0" and kind != "skill":
                raise Problem(f"{where}：入口（T0）不留灰格")
            t.items[name] = dict(kind=kind, branch=bid, tier=tier, stage=sid, blurb=blurb)
        elif kind == "needs":
            _, after, before, hard, what = parts
            if hard not in ("hard", "soft"):
                raise Problem(f"{where}：第三栏只能是 hard 或 soft")
            t.needs.append((after, before, hard == "hard", what))
        elif kind == "synergy":
            _, a, b, why = parts
            t.synergy.append((a, b, why))
        else:
            _, cid, name, when, steps = parts
            t.combos.append((cid, name, when, [s.strip() for s in steps.split(">")]))

    for n, it in t.items.items():
        if it["kind"] != "skill" and n in names:
            raise Problem(f"{rel}：{n} 已经写好了（skills/{n}/SKILL.md 存在），把 {it['kind']} 改成 skill；草稿转正的同时删掉 drafts/{n}")
    have = {n for n, it in t.items.items() if it["kind"] == "skill"}
    missing = sorted(set(names) - have)
    if missing:
        raise Problem(f"{rel} 里没有这些技能：{'、'.join(missing)}。给每个加一行 skill")
    for n in sorted(have - set(names)):
        raise Problem(f"{rel}：{n} 写成了 skill，但 skills/{n}/SKILL.md 不存在。还没写就改成 slot")
    drafts = set(read_drafts())
    for n, it in t.items.items():
        if it["kind"] == "draft" and n not in drafts:
            raise Problem(f"{rel}：{n} 写成了 draft，但 drafts/{n}/SKILL.md 不存在。还没起草就改回 slot")
        if it["kind"] != "draft" and n in drafts:
            raise Problem(f"{rel}：drafts/{n}/SKILL.md 存在，但 {n} 写成了 {it['kind']}。草稿写成 draft；已转正就删掉 drafts/{n}")
    for n in sorted(drafts - set(t.items)):
        raise Problem(f"drafts/{n} 在 {rel} 里没有对应的行。加一行 draft，或删掉这个草稿")

    def known(name, where):
        if name not in t.items:
            raise Problem(f"{rel} {where}：{name} 不是技能也不是灰格")

    for after, before, hard, _ in t.needs:
        known(after, "needs")
        known(before, "needs")
        ta, tb = t.items[after]["tier"], t.items[before]["tier"]
        if tb > ta:
            raise Problem(f"{rel}：{after}（{ta}）的前置 {before} 在更高的层（{tb}）。前置的层不能高于后一个")
        if hard and ta == "T1":
            raise Problem(f"{rel}：{after} 在 T1（被动），不能有硬前置。要么改成 soft，要么把它挪到 T2")
        if hard and t.items[after]["kind"] != "slot" and t.items[before]["kind"] == "slot":
            raise Problem(
                f"{rel}：{after} 硬依赖灰格 {before}。灰格还没写，这个前置永远满足不了；"
                f"改成 soft（写明没有它时用什么代替），或者先把 {before} 起草或点亮"
            )
    for n, it in t.items.items():
        if it["tier"] == "T3" and not any(a == n for a, *_ in t.needs):
            raise Problem(f"{rel}：{n} 在 T3（进阶），至少要有一个 needs 前置")
    # 前置不能成环
    graph = {}
    for after, before, *_ in t.needs:
        graph.setdefault(after, []).append(before)
    state = {}

    def visit(n, path):
        if state.get(n) == 1:
            raise Problem(f"{rel}：前置成环：{' → '.join(path + [n])}")
        if state.get(n) == 2:
            return
        state[n] = 1
        for m in graph.get(n, []):
            visit(m, path + [n])
        state[n] = 2

    for n in list(graph):
        visit(n, [])
    for a, b, _ in t.synergy:
        known(a, "synergy")
        known(b, "synergy")
    in_combo = set()
    for cid, name, _, steps in t.combos:
        for s in steps:
            if s.startswith("/") or s.startswith("pstack "):
                if s not in external:
                    raise Problem(f"{rel} 连招 {name}：{s} 没有登记在 scripts/external-skills.txt")
            else:
                known(s, f"连招 {name}")
                in_combo.add(s)
    for n in sorted(have):
        if t.items[n]["tier"] != "T0" and n not in in_combo:
            raise Problem(f"{rel}：技能 {n} 不在任何连招里。把它放进最近的一套连招，或新写一套")
    total = len(t.items)
    if total > CAP:
        raise Problem(f"{rel}：技能加灰格共 {total} 个，超过上限 {CAP}。先删灰格，或并入、替换现有技能")
    return t


def check_refs(names):
    """技能正文、README、AGENTS 里的 rndstack:<名> 都要指向现有的技能。"""
    files = [ROOT / "README.md", ROOT / "AGENTS.md"] + sorted((ROOT / "skills").glob("*/*.md")) + sorted((ROOT / "drafts").glob("*/SKILL.md"))
    for f in files:
        for n, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            for ref in REF.findall(line):
                if ref not in names:
                    raise Problem(f"{f.relative_to(ROOT)}:{n}：rndstack:{ref} 不是现有的技能（改名或删技能时漏改了？）")


# ---------------------------------------------------------------- 文字版


def text_tree(t, count):
    """整棵文字版技能树，写进 skills/start/skill-tree.md。"""
    slots = len(t.skills(kind="slot"))
    drafts = len(t.skills(kind="draft"))
    entry = t.skills(tier="T0")
    out = [f"RnDStack 技能树  {count}/{CAP}（另有草稿 {drafts} 个、灰格 {slots} 个）", f"├─ 入口：{'、'.join(entry)}"]
    for i, (bid, name, note) in enumerate(t.branches):
        last = i == len(t.branches) - 1
        skills = [s for s in t.skills(branch=bid) if t.items[s]["tier"] != "T0"]
        n_slot = len(t.skills(branch=bid, kind="slot"))
        n_draft = len(t.skills(branch=bid, kind="draft"))
        out.append(f"{'└─' if last else '├─'} {name}（{note}；" + (f"草稿 {n_draft}，" if n_draft else "") + f"灰格 {n_slot}）")
        pad = "   " if last else "│  "
        for j, s in enumerate(skills):
            it = t.items[s]
            out.append(f"{pad}{'└─' if j == len(skills) - 1 else '├─'} {it['tier']} {s}")
    head = [
        "# RnDStack 技能树（文字版）",
        "",
        "由 `scripts/skill-tree.py` 从 `scripts/skill-tree.txt` 生成，不要手改。用户说“显示技能树”或第一次在这个项目里用 `rndstack:start` 时，把下面这棵树原样输出。",
        "",
    ]
    tail = ["", "## 连招的招式", "", "走连招时照这里的顺序。带“草稿”的招式照 `drafts/<名>/SKILL.md` 做并说明是草稿；带“灰格”的还没写，照 `scripts/skill-tree.txt` 里它的一句话说明手工做。", ""]
    for cid, name, when, steps in t.combos:
        chain = " → ".join(s if s not in t.items or t.items[s]["kind"] == "skill" else f"{s}（{KIND_WORD[t.items[s]['kind']]}）" for s in steps)
        tail.append(f"- **{name}**（`{cid}`）：{chain}")
    return "\n".join(head) + "```text\n" + "\n".join(out) + "\n```\n" + "\n".join(tail) + "\n"


def start_block(t, count):
    """start 里的一行概况和连招清单。"""
    slots = len(t.skills(kind="slot"))
    drafts = len(t.skills(kind="draft"))
    rows = [
        f"概况：`RnDStack {count}/{CAP} 个技能（另有草稿 {drafts}、灰格 {slots}），{len(t.combos)} 套连招`",
        "",
        "连招（`/rndstack:start <标识或名称>` 一句话启动，做法见同目录的 `combos.md`，每套的招式顺序见同目录 `skill-tree.md` 的“连招的招式”；"
        "标了“未就绪”的，一半或更多招式是灰格）：",
        "",
    ]
    for cid, name, when, steps in t.combos:
        flag = "，**未就绪**" if t.not_ready(steps) else ""
        rows.append(f"- **{name}**（`{cid}`；{t.ready_text(steps)}{flag}）：{when}")
    return "\n".join(rows) + "\n"


def mermaid(t, count):
    def q(s):
        return s.replace('"', "#quot;")

    out = ["```mermaid", "flowchart LR", f'  root(["RnDStack 技能树<br/>{count}/{CAP}"])']
    for bid, name, _ in t.branches:
        out.append(f'  root --> b_{bid}["{q(name)}"]')
        for s, it in t.items.items():
            if it["branch"] != bid:
                continue
            node = "s_" + s.replace("-", "_")
            label = f"{it['tier']} {s}"
            if it["kind"] == "skill":
                out.append(f'  b_{bid} --> {node}(["{label}"])')
            else:
                out.append(f'  b_{bid} -.- {node}["{label}"]:::{it["kind"]}')
    for after, before, hard, _ in t.needs:
        a, b = "s_" + after.replace("-", "_"), "s_" + before.replace("-", "_")
        out.append(f"  {b} {'==>' if hard else '-->'} {a}")
    out.append("  classDef slot stroke-dasharray: 4 3,color:#8a887f")
    out.append("  classDef draft stroke-dasharray: 4 3,fill:#f3e3d9")
    out.append("```")
    return "\n".join(out) + "\n"


def step_md(t, s, here=None):
    if s.startswith("/"):
        return f"gstack `{s}`"
    if s.startswith("pstack "):
        return f"pstack `{s[7:]}`"
    if t.items[s]["kind"] != "skill":
        return f"{s}（{KIND_WORD[t.items[s]['kind']]}）"
    if s == here:
        return f"**{s}**"
    return f"`{s}`"


def readme_block(t, count, icons):
    slots = t.skills(kind="slot")
    drafts = t.skills(kind="draft")
    out = [
        f"当前 **{count}/{CAP}** 个技能，另有 {len(drafts)} 个草稿和 {len(slots)} 个灰格。灰格是规划好、还没写的技能；"
        "草稿是照外部资料先写好的一版，放在 `drafts/`，不随插件安装，等真实项目里用过、有了出处再转正（规则见 `skills/distill/SKILL.md`）。"
        "每一行是一个分支，每一列是一层：T1 被动（各阶段常驻）、T2 主动（要一个阶段产物）、T3 进阶（要前一招的产物）。"
        "虚线圈是灰格，半亮的是草稿。",
        "",
        f'<img src="docs/skill-tree.svg" width="100%" alt="RnDStack 技能树，{count}/{CAP} 个技能，{len(slots)} 个灰格">',
        "",
        "<details><summary>文字版（Mermaid，粗箭头是硬前置）</summary>",
        "",
        mermaid(t, count).rstrip("\n"),
        "",
        "</details>",
        "",
        "| | 技能 | 分支 | 层 | 主要阶段 | 作用 |",
        "|---|---|---|---|---|---|",
    ]
    bname = {b: n for b, n, _ in t.branches}
    for bid, _, _ in t.branches:
        for s in t.skills(branch=bid):
            it = t.items[s]
            out.append(
                f'| <img src="docs/icons/{s}.svg" width="56" height="56" alt=""> | `/rndstack:{s}` | {bname[bid]} '
                f"| {it['tier']} {TIERS[it['tier']]} | {t.stage_label(it['stage'])} | {it['blurb'].replace('|', '&#124;')} |"
            )
    out += ["", "### 连招", "",
            "一串有固定顺序的技能，前一招交出的产物是后一招的前置。缺了某一招的产物，就回到交出它的那一招。"
            "一句话启动：`/rndstack:start <标识>`（其它平台 `/rndstack-start <标识>`），或者说“走<连招名>这套连招”；"
            "之后每招做完会提示并进入下一招，要你拍板、代价大或停在 PR 时停下等你。"
            "“就绪”数的是有现成技能的招数（gstack、pstack 的也算）；一半或更多是灰格的标“未就绪”，起手前 start 会先说明再问你。", "",
            "| 连招 | 标识 | 什么时候起手 | 就绪 | 招式 |", "|---|---|---|---|---|"]
    for cid, name, when, steps in t.combos:
        ok, _, _ = t.readiness(steps)
        flag = "，未就绪" if t.not_ready(steps) else ""
        out.append(f"| {name} | `{cid}` | {when} | {ok}/{len(steps)}{flag} | {' → '.join(step_md(t, s) for s in steps)} |")
    out += ["", "### 按阶段看", "", "| 阶段 | 用到的 gstack、pstack | 主要在这一阶段的技能 |", "|---|---|---|"]
    for sid, (name, note) in t.stages.items():
        if sid == "0":
            continue
        here = [s for s in t.skills() if t.items[s]["stage"] == sid]
        out.append(f"| {t.stage_label(sid)} | {note} | {'、'.join(f'`{s}`' for s in here)} |")
    out += ["", f"<details><summary>{len(drafts)} 个草稿</summary>", "", "| 草稿 | 分支 | 层 | 主要阶段 | 做什么 |", "|---|---|---|---|---|"]
    for bid, _, _ in t.branches:
        for s in t.skills(branch=bid, kind="draft"):
            it = t.items[s]
            out.append(f"| [{s}](drafts/{s}/SKILL.md) | {bname[bid]} | {it['tier']} | {t.stage_label(it['stage'])} | {it['blurb']} |")
    out += ["", "</details>", ""]
    out += ["", f"<details><summary>{len(slots)} 个灰格</summary>", "", "| 灰格 | 分支 | 层 | 主要阶段 | 打算做什么 |", "|---|---|---|---|---|"]
    for bid, _, _ in t.branches:
        for s in t.skills(branch=bid, kind="slot"):
            it = t.items[s]
            out.append(f"| {s} | {bname[bid]} | {it['tier']} | {t.stage_label(it['stage'])} | {it['blurb']} |")
    out += ["", "</details>", ""]
    return "\n".join(out)


def links_block(t, s):
    """每个 SKILL.md 末尾的"在技能树里的位置"。"""
    it = t.items[s]
    bname = {b: n for b, n, _ in t.branches}
    out = [
        "## 在技能树里的位置",
        "",
        f"分支：{bname[it['branch']]} · 层：{it['tier']} {TIERS[it['tier']]} · 主要阶段：{t.stage_label(it['stage'])}"
        + (" · 状态：草稿（未经实战，不随插件安装）" if it["kind"] == "draft" else ""),
        "",
    ]

    def ref(n):
        kind = t.items[n]["kind"]
        if kind == "slot":
            return f"{n}（灰格，还没写）"
        if kind == "draft":
            return f"{n}（草稿，见本仓库 drafts/{n}/SKILL.md）"
        return f"`rndstack:{n}`"

    rows = []
    for after, before, hard, what in t.needs:
        if after == s:
            rows.append(f"- 前置：{ref(before)}，交来{what}（{'必须先有' if hard else '推荐先做，没有就在这里补'}）")
    for after, before, hard, what in t.needs:
        if before == s:
            rows.append(f"- 后续：{ref(after)}，交给它{what}")
    for a, b, why in t.synergy:
        if s in (a, b):
            rows.append(f"- 协同：{ref(b if a == s else a)}，{why}")
    for _, name, _, steps in t.combos:
        for i, step in enumerate(steps):
            if step != s:
                continue
            prev = f"上一招 {step_md(t, steps[i - 1]) if steps[i - 1] not in t.items else ref(steps[i - 1])}" if i else "起手"
            nxt = f"下一招 {step_md(t, steps[i + 1]) if steps[i + 1] not in t.items else ref(steps[i + 1])}" if i + 1 < len(steps) else "收招"
            rows.append(f"- 连招“{name}”第 {i + 1}/{len(steps)} 招：{prev}；{nxt}")
    if s != "start" and any(s in steps for *_, steps in t.combos):
        rows.append(
            "- 正在走连招时：这一招做完，说一句“第几招完成，交出了什么；下一招是什么”，直接进入下一招；"
            "下一招要用户拍板、代价大或交付停在 PR 时停下等用户。细则见 `rndstack:start` 同目录的 `combos.md`。"
        )
    if not rows:
        rows.append(
            "- 入口技能，不在连招里：它把你送进各个连招。" if it["tier"] == "T0"
            else "- 不在连招里，也没有登记前置和后续：遇到 description 写的场景时单独使用。"
        )
    return "\n".join(out + rows) + "\n"


# ---------------------------------------------------------------- 图


def _width(text, size):
    """估算一行字的宽度：汉字按一个字号，其余按 0.56 个字号。"""
    return sum(size if ord(c) > 0x2E80 else size * 0.56 for c in text)


def _wrap(text, size, limit, lines=2):
    """按“、；，”和空格断行，不把英文词拆开。"""
    tokens = re.findall(r"[^、；，\s]+[、；，]?\s*|\s+", text)
    out, cur = [], ""
    for tok in tokens:
        if cur and _width(cur + tok.rstrip(), size) > limit:
            out.append(cur.rstrip())
            cur = tok
        else:
            cur += tok
    out.append(cur.rstrip())
    if len(out) > lines:
        out = out[:lines]
        out[-1] = out[-1] + "…"
    return out


def tree_svg(t, count, icons, standalone):
    """技能树图：上面一条入口，下面每个分支一行、每层一列；已有技能带图标，灰格是虚线圈。

    standalone=True 时写成独立文件（docs/skill-tree.svg，README 引用），颜色写死在里面；
    否则内联进介绍页，颜色跟页面的 CSS 变量走（.tree 的样式）。
    """
    e = html.escape
    W, LH, PAD = 1020, 50, 18
    LX, T1X, T2X, T2X2, T3X = 32, 222, 410, 604, 798  # 分支名、T1、T2 两栏、T3 的左边
    slots = len(t.skills(kind="slot"))
    drafts = len(t.skills(kind="draft"))
    body, y = [], 28
    body.append(f'<text class="ink serif" x="{LX}" y="{y + 22}" font-size="24">RnDStack 技能树</text>')
    body.append(
        f'<text class="clay serif" x="{LX + 196}" y="{y + 22}" font-size="22">{count}<tspan class="mute" font-size="14">/{CAP}'
        f"　草稿 {drafts} · 灰格 {slots}</tspan></text>"
    )
    # 图例：右上角
    lx = W - LX - 250
    body.append(f'<circle class="ink" cx="{lx + 6}" cy="{y + 17}" r="5"/><text class="mute" x="{lx + 16}" y="{y + 21}" font-size="12">现成技能</text>')
    body.append(f'<circle class="slot" cx="{lx + 90}" cy="{y + 17}" r="6"/><path class="half" d="M{lx + 90} {y + 11}a6 6 0 0 0 0 12z"/>'
                f'<text class="mute" x="{lx + 101}" y="{y + 21}" font-size="12">草稿（未经实战）</text>')
    body.append(f'<circle class="slot" cx="{lx + 212}" cy="{y + 17}" r="6"/><text class="mute" x="{lx + 223}" y="{y + 21}" font-size="12">灰格</text>')
    y += 48
    # 入口
    entry = t.skills(tier="T0")
    body.append(f'<rect class="card" x="{LX - 8}" y="{y}" width="{W - 2 * LX + 16}" height="76" rx="14"/>')
    body.append(f'<text class="ink serif" x="{LX + 8}" y="{y + 44}" font-size="18">T0 入口</text>')
    x = T1X
    for s in entry:
        body.append(f'<svg class="ico" x="{x}" y="{y + 6}" width="64" height="64" viewBox="0 0 48 48">{icons[s]}</svg>')
        body.append(f'<text class="ink mono" x="{x + 72}" y="{y + 43}" font-size="14">{s}</text>')
        x += 82 + _width(s, 14) + 24
    body.append(f'<text class="mute" x="{T2X2}" y="{y + 43}" font-size="13">判断在第几阶段，送进对应的连招</text>')
    y += 76 + 30
    for tx, tier in ((T1X, "T1"), (T2X, "T2"), (T3X, "T3")):
        body.append(f'<text class="ink serif" x="{tx}" y="{y}" font-size="16">{tier} {TIERS[tier]}</text>')
        body.append(f'<text class="mute" x="{tx}" y="{y + 20}" font-size="12">{TIER_NOTE[tier]}</text>')
    y += 36

    def cell(s, cx, cy):
        it = t.items[s]
        tip = f"<title>{e(s)}（{KIND_WORD.get(it['kind'], '技能')}）：{e(it['blurb'])}</title>"
        if it["kind"] == "skill":
            body.append(f'<a href="{REPO_URL}/{s}/SKILL.md">{tip}')
            body.append(f'<svg class="ico" x="{cx}" y="{cy - 28}" width="48" height="48" viewBox="0 0 48 48">{icons[s]}</svg>')
            fit = ' textLength="134" lengthAdjust="spacingAndGlyphs"' if len(s) >= 18 else ""
            body.append(f'<text class="ink mono" x="{cx + 50}" y="{cy}" font-size="12"{fit}>{s}</text></a>')
        elif it["kind"] == "draft":
            body.append(f'<a href="{DRAFT_URL}/{s}/SKILL.md">{tip}')
            body.append(f'<circle class="slot" cx="{cx + 13}" cy="{cy - 4}" r="7"/>')
            body.append(f'<path class="half" d="M{cx + 13} {cy - 11}a7 7 0 0 0 0 14z"/>')
            body.append(f'<text class="ink mono" x="{cx + 30}" y="{cy}" font-size="12">{s}</text></a>')
        else:
            body.append(f'<g>{tip}')
            body.append(f'<circle class="slot" cx="{cx + 13}" cy="{cy - 4}" r="7"/>')
            body.append(f'<text class="mute mono" x="{cx + 30}" y="{cy}" font-size="12">{s}</text></g>')

    for bid, name, note in t.branches:
        cols = [[s for s in t.items if t.items[s]["branch"] == bid and t.items[s]["tier"] == tier] for tier in ("T1", "T2", "T3")]
        lines = _wrap(note, 12, 180)
        rows = max(len(cols[0]), (len(cols[1]) + 1) // 2, len(cols[2]), 2 + len(lines) // 2)
        h = rows * LH + PAD
        body.append(f'<path class="ln" d="M{LX} {y}H{W - LX}"/>')
        n_have = len(t.skills(branch=bid))
        n_all = len([s for s in t.items if t.items[s]["branch"] == bid])
        body.append(f'<text class="ink serif" x="{LX}" y="{y + 30}" font-size="17">{e(name)}</text>')
        body.append(f'<text class="clay mono" x="{LX}" y="{y + 50}" font-size="12">{n_have}/{n_all}</text>')
        for k, line in enumerate(lines):
            body.append(f'<text class="mute" x="{LX}" y="{y + 70 + 16 * k}" font-size="12">{e(line)}</text>')
        base = y + 38
        for i, s in enumerate(cols[0]):
            cell(s, T1X, base + i * LH)
        for i, s in enumerate(cols[1]):
            cell(s, T2X if i % 2 == 0 else T2X2, base + (i // 2) * LH)
        for i, s in enumerate(cols[2]):
            cell(s, T3X, base + i * LH)
        y += h
    body.append(f'<path class="ln" d="M{LX} {y}H{W - LX}"/>')
    H = y + 28
    out = []
    if standalone:
        out.append(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
            f'font-family="ui-sans-serif, system-ui, -apple-system, \'PingFang SC\', \'Hiragino Sans GB\', \'Microsoft YaHei\', \'Noto Sans CJK SC\', sans-serif">'
        )
        out.append(
            "<style>.bg{fill:#faf9f5}.ln{fill:none;stroke:#e3dfd3;stroke-width:1.2}.ink{fill:#141413}.mute{fill:#8a887f}"
            ".clay{fill:#c96442}.card{fill:#f0eee6}.slot{fill:none;stroke:#b5b1a5;stroke-width:1.4;stroke-dasharray:3 3}.half{fill:#c96442;fill-opacity:.55}"
            ".ico{fill:none;stroke:#141413;stroke-width:1.75;stroke-linecap:round;stroke-linejoin:round}"
            ".ico .ac{fill:url(#clay-glaze) #c96442;fill-opacity:.72;stroke:none}.serif{font-family:'Iowan Old Style',Palatino,'Songti SC','Noto Serif CJK SC',Georgia,serif}"
            ".mono{font-family:ui-monospace,'SF Mono',Menlo,Consolas,monospace}"
            "@media (prefers-color-scheme: dark){.bg{fill:#262624}.ln{stroke:#3d3c38}.ink{fill:#f5f4ed}.mute{fill:#8f8d85}"
            ".clay{fill:#d97757}.card{fill:#30302e}.slot{stroke:#6b6a64}.half{fill:#d97757}.ico{stroke:#f5f4ed}}</style>"
        )
        out.append(EFFECTS)
        out.append(f'<rect class="bg" width="{W}" height="{H}" rx="18"/>')
    else:
        out.append(f'<svg class="tree" viewBox="0 0 {W} {H}" role="img" aria-label="RnDStack 技能树，{count}/{CAP} 个技能，{drafts} 个草稿，{slots} 个灰格">')
    out += body
    out.append("</svg>")
    return "\n".join(out) + "\n"


# ---------------------------------------------------------------- 介绍页


def html_block(t, count, icons):
    e = html.escape
    slots = len(t.skills(kind="slot"))
    drafts = len(t.skills(kind="draft"))
    out = [
        f'    <p class="tree-count"><b>{count}</b>/{CAP}<span>个技能，另有 {drafts} 个草稿、{slots} 个灰格待点亮；上限 {CAP} 个</span></p>',
        '    <figure class="tree-fig">',
        tree_svg(t, count, icons, False).rstrip("\n"),
        "    </figure>",
        # 宽屏上树图已经全有了，说明默认收起（页面脚本去掉 open）；窄屏不显示树图，这里就是技能树
        f'    <details class="skill-list" open><summary>逐个看 {count} 个技能的说明，以及各分支的草稿和灰格</summary>',
        '    <div class="groups">',
    ]
    for bid, name, note in t.branches:
        out.append('      <div class="group">')
        out.append(f"        <h3>{e(name)}<small>{e(note)}</small></h3>")
        out.append('        <div class="skills">')
        for s in t.skills(branch=bid):
            it = t.items[s]
            out.append(
                f'          <a class="skill" href="{REPO_URL}/{s}/SKILL.md">'
                f'<svg class="ico" viewBox="0 0 48 48" aria-hidden="true">{icons[s]}</svg>'
                f'<div><b>{s}</b><i>{it["tier"]} {TIERS[it["tier"]]} · {e(t.stage_label(it["stage"]))}</i><p>{e(it["blurb"])}。</p></div></a>'
            )
        half = t.skills(branch=bid, kind="draft")
        if half:
            out.append('          <p class="slots drafts">草稿：' + "".join(
                f'<a href="{DRAFT_URL}/{s}/SKILL.md" title="{e(t.items[s]["blurb"])}">{s}</a>' for s in half) + "</p>")
        grey = t.skills(branch=bid, kind="slot")
        if grey:
            out.append('          <p class="slots">灰格：' + "".join(
                f'<span title="{e(t.items[s]["blurb"])}">{s}</span>' for s in grey) + "</p>")
        out.append("        </div>")
        out.append("      </div>")
    out.append("    </div>")
    out.append("    </details>")
    out.append('    <h3 class="combos-h">连招</h3>')
    out.append('    <p class="combos-p">一串有固定顺序的技能，前一招交出的产物是后一招的前置；缺了哪一招的产物，就回到交出它的那一招。输入 <code>/rndstack:start &lt;标识&gt;</code> 一句话启动，之后每招做完会提示并进入下一招。</p>')
    out.append('    <p class="legend"><span><svg class="ico" viewBox="0 0 48 48" aria-hidden="true">' + icons["start"] + '</svg>现成技能</span>'
               '<span class="ext">/gstack、pstack 的技能</span><span class="grey half">草稿，未经实战</span><span class="grey">灰格，还没写</span></p>')
    out.append('    <div class="combos">')
    for cid, name, when, steps in t.combos:
        chips = []
        for s in steps:
            if s.startswith("/") or s.startswith("pstack "):
                chips.append(f'<span class="ext">{e(s)}</span>')
            elif t.items[s]["kind"] == "slot":
                chips.append(f'<span class="grey">{s}</span>')
            elif t.items[s]["kind"] == "draft":
                chips.append(f'<span class="grey half">{s}</span>')
            else:
                chips.append(f'<span><svg class="ico" viewBox="0 0 48 48" aria-hidden="true">{icons[s]}</svg>{s}</span>')
        low = t.not_ready(steps)
        ready = f'<b class="ready{" low" if low else ""}">{e(t.ready_text(steps))}{"，未就绪" if low else ""}</b>'
        out.append(f'      <div class="combo"><h4>{e(name)}<small>{e(when)}</small></h4><p class="meta"><code>/rndstack:start {cid}</code>{ready}</p><p class="chain">{"<i>→</i>".join(chips)}</p></div>')
    out.append("    </div>")
    return "\n".join(out) + "\n"


SLOT_ICON = re.compile(r'<svg class="ico" data-skill="([a-z0-9-]+)" viewBox="0 0 48 48" aria-hidden="true">.*?</svg>', re.S)


def fill_slots(text, icons, rel):
    """把页面里技能树之外写着 data-skill 的图标位填上对应技能的图标（流程图等处）。"""
    def sub(m):
        if m.group(1) not in icons:
            raise Problem(f"{rel}：图标位 data-skill=\"{m.group(1)}\" 不是现有的技能")
        return f'<svg class="ico" data-skill="{m.group(1)}" viewBox="0 0 48 48" aria-hidden="true">{icons[m.group(1)]}</svg>'
    return SLOT_ICON.sub(sub, text)


def put(old, mk, block, rel, append=False):
    pat, start, end = mk
    found = len(pat.findall(old))
    if found == 0 and append:
        return old.rstrip("\n") + "\n\n" + start + block + end + "\n"
    if found != 1:
        raise Problem(f"{rel} 里要有且只有一对 {start.split('（')[0]} --> 和 {end} 标记")
    return pat.sub(lambda m: m.group(1) + start + block + m.group(1) + end, old)


def main(argv):
    if argv not in ([], ["--check"]):
        print(__doc__.strip(), file=sys.stderr)
        return 2
    check = bool(argv)
    try:
        names = read_skills()
        tree = read_tree(names, read_external())
        drawings = {n: read_icon(n) for n in names}
        icons = {n: RELIEF + " ".join(body.splitlines()) + "</g>" for n, body in drawings.items()}
        strays = sorted(f.stem for f in ICONS.glob("*.svg") if f.stem not in icons)
        if strays:
            raise Problem(f"docs/icons 里这些图标没有对应的技能：{'、'.join(strays)}。技能删掉或改名时图标跟着删或改名")
        check_refs(set(names))
        count = len(names)
        if count >= NEAR:
            print(f"技能树：{count}/{CAP}，接近上限。再加之前先合并或替换。", file=sys.stderr)

        outputs = {}  # 相对路径 -> 新内容
        for name, drawing in drawings.items():
            outputs[f"docs/icons/{name}.svg"] = f"{ICON_HEAD}{EFFECTS}\n{RELIEF}\n{drawing}\n</g>\n</svg>\n"
        outputs["docs/skill-tree.svg"] = tree_svg(tree, count, icons, True)

        def edit(rel, fn):
            path = ROOT / rel
            cur = outputs.get(rel)
            if cur is None:
                cur = path.read_text(encoding="utf-8") if path.is_file() else ""
            outputs[rel] = fn(cur)

        edit("docs/index.html", lambda s: put(s, marker("relief", "效果改 scripts/icon-effects.svg"), EFFECTS + "\n", "docs/index.html"))
        edit("README.md", lambda s: put(s, TREE, readme_block(tree, count, icons), "README.md"))
        edit("docs/index.html", lambda s: fill_slots(put(s, TREE, html_block(tree, count, icons), "docs/index.html"), icons, "docs/index.html"))
        edit("skills/start/SKILL.md", lambda s: put(s, TREE, start_block(tree, count), "skills/start/SKILL.md"))
        outputs["skills/start/skill-tree.md"] = text_tree(tree, count)
        for n in names:
            rel = f"skills/{n}/SKILL.md"
            edit(rel, lambda s, n=n, rel=rel: put(s, LINKS, links_block(tree, n), rel, append=True))
        for n in tree.skills(kind="draft"):
            rel = f"drafts/{n}/SKILL.md"
            edit(rel, lambda s, n=n, rel=rel: put(s, LINKS, links_block(tree, n), rel, append=True))
        for rel in ("README.md", "AGENTS.md", "docs/index.html"):
            edit(rel, lambda s: COUNT.sub(f"<!-- skill-count -->{count}<!-- /skill-count -->", s))
        version = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))["version"]
        edit("docs/index.html", lambda s: BRAND.sub(f"RnDStack <small>{version}</small>", s))
    except Problem as p:
        print(f"技能树：{p}", file=sys.stderr)
        return 2

    stale = []
    for rel, new in outputs.items():
        path = ROOT / rel
        old = path.read_text(encoding="utf-8") if path.is_file() else ""
        if new != old:
            stale.append(rel)
            if not check:
                path.write_text(new, encoding="utf-8")
    slots = len(tree.skills(kind="slot"))
    if check and stale:
        print(f"技能树过期：{'、'.join(stale)}。运行 scripts/skill-tree.py 重新生成后提交。", file=sys.stderr)
        return 1
    print(f"技能树：{count}/{CAP}，草稿 {len(tree.skills(kind='draft'))} 个，灰格 {slots} 个，" + ("各处都是最新的" if not stale else f"已更新 {len(stale)} 个文件"))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
