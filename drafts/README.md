# 草稿

这里是按外部资料先写好的技能草稿，对应 `scripts/skill-tree.txt` 里的 `draft` 行，在技能树里显示为半亮格子。

- **不安装。** 插件只加载 `skills/`，`scripts/install.sh` 也只复制 `skills/`，所以草稿不会出现在技能列表里。连招走到草稿这一步时，`rndstack:start` 会让助手读这里的文件照做。
- **规则都标了外部来源，但没有实战出处。** 用的时候照做，把不合用的地方记进会话记录。
- **转正**按 `skills/distill/SKILL.md`：每条规则换成或补上一次真实发生的事，用不上的删掉；移到 `skills/<名>/`，删掉"草稿：未经实战"那行和来源一节的提示语，画图标，把 `draft` 改成 `skill`，运行 `scripts/skill-tree.py`。
