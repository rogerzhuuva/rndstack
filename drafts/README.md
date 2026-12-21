# 草稿

这里放按外部资料先写好、还没装上的技能草稿，对应 `scripts/skill-tree.txt` 里的 `draft` 行，在技能树里显示为半亮格子。

**现在这里是空的。** 2026-12-21 用户决定把当时的 42 个草稿全部装成正式技能，它们已移到 `skills/`，开头标着“未经实战”，说明见 `skills/distill/SKILL.md`；和上游技能的分工对照表移到了 `docs/upstream-split.md`。

以后再有只有外部资料、还不想装上的技能，仍然放这里：

- **不安装。** 插件只加载 `skills/`，`scripts/install.sh` 也只复制 `skills/`。
- **规则都标外部来源**，文件里要有“草稿：未经实战”和“## 来源”一节。
- **转正**按 `skills/distill/SKILL.md`：补上实战出处，移到 `skills/<名>/`，画图标，把 `draft` 改成 `skill`，在 `scripts/triggers.txt` 补触发句，运行 `scripts/skill-tree.py`。
