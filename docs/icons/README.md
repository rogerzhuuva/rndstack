# 技能图标与页面样式

每个技能一个图标：`docs/icons/<技能名>.svg`，文件名等于 `skills/` 下的目录名。`scripts/skill-tree.py` 把图标画进技能树图 `docs/skill-tree.svg`（README 和介绍页都显示它），内联进介绍页 `docs/index.html` 的技能区，填进页面上写着 `data-skill="<技能名>"` 的图标位（流程图里就是这样放的），并在 README 的技能表里引用；新增、删除、改名技能时图标跟着走，缺了或不合下面的画法，脚本和 CI 都会失败并说明原因。

## 图标的画法

简约的线条插画，一眼能看出这个技能做的事（例：`distill` 是蒸馏瓶滴下一滴，`decision-gate` 是岔路口的路牌）。

- 坐标系 48×48，独立文件显示为 96×96，主体留出 4 左右的边距。
- 只用线条：线宽 1.75，圆头圆角，不填色。笔画 3 到 8 笔，宁少勿多，不写字（问号、Σ 这类符号可以）。
- 加一块点缀色块：`class="ac"`，有且只有一个。它是淡赭橙的实心块，放在主体后面，和线条错开一两个单位，像手工套色没对准。线条画在色块之后。
- 只用 `path`、`circle`、`ellipse`、`rect`、`line`、`polyline`、`polygon`；不写颜色、线宽、`style`，这些统一由外层定。页面上线条是正文色，色块是赭橙。

模板（开头两行一字不差，脚本会核对）：

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48" width="96" height="96" fill="none" stroke="#C15F3C" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round">
<style>.ac{fill:url(#clay-glaze) #C15F3C;fill-opacity:.72;stroke:none}</style>
<circle class="ac" cx="31" cy="29" r="7.5"/>
<path d="..."/>
</svg>
```

立体效果由 `scripts/icon-effects.svg` 统一控制。生成器把渐变和浮雕滤镜写入独立图标、技能树和网页。改现有图标时只编辑 `<g filter="url(#raised-ink)">` 里的线稿，新图标照上面的模板画即可。

画完运行 `scripts/skill-tree.py`，用浏览器打开 `docs/index.html`，深色和浅色各看一眼，和相邻的图标比一比粗细和疏密。

## 页面的样式

介绍页参考 Claude 的视觉气质，不用 Anthropic 或 Claude 的商标、标志和官方素材：

- 暖米白底（`#faf9f5`），卡片用略深的米色（`#f0eee6`）而不是边框；深色模式是暖灰（`#262624`）。
- 标题用衬线字体、字重 400；正文无衬线，行高宽松，留白充足。
- 赭橙（`#c96442`）只做点缀：技能数、链接提示、图标色块，不铺大面积。
- 四种角色色：gstack 橄榄绿、rndstack 赭橙、pstack 灰蓝、人来定 暗金。
- 页面是单个文件，不引外部字体、脚本和图片。颜色都在 `docs/index.html` 开头的 CSS 变量里改。

页面上别处要放某个技能的图标，写一个空的 `<svg class="ico" data-skill="<技能名>" viewBox="0 0 48 48" aria-hidden="true"></svg>`，脚本会填上。流程图里 gstack、pstack 阶段的图标不是技能图标，直接写在页面里，画法相同。

技能区（`skill-tree:start` 到 `skill-tree:end` 之间）由脚本生成，不手改；要改它的样子，改脚本里的 `html_block` 和页面里 `.skill`、`.ico` 的样式。
