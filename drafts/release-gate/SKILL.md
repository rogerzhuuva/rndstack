---
name: release-gate
description: 交付关口。代码、模型或报告要交给用户、上线或提交之前，由人过一道关：写明验证证据、已知没做的事、怎么分阶段放出、出问题怎么回滚。用户说"可以发了吗""上线前过一遍"时使用。
---

# 交付关口

> 草稿：未经实战。下面的规则取自外部资料，还没在真实项目里用过。照着做，并把不合用的地方记进会话记录；用过之后按 rndstack:distill 转正。

> 和上游的分工：gstack 的 /gstack-ship 管跑测试、审改动、开合并请求，/land-and-deploy 和 /canary 管部署和部署后的观察。这份草稿只管合并之前由人把关的那一页：验证证据、没做的事、回滚办法；不重复 /gstack-ship 已经做的检查。

## 为什么

交付是最难撤回的一步。"测试都过了"只说明测到的部分没问题；关口要回答的是：没测到什么、出了事多快能发现、能不能退回去。答不上来就不该放行。

## 做法

1. **写交付单**，一页：交付什么（版本号或提交号）、给谁、改了什么。
2. **列证据。** 每项验证一行：做了什么检查、结果、证据在哪（日志、报告、截图）。没有证据的写"未验证"。
3. **列没做的事。** 已知问题、跳过的检查、没覆盖的场景。
4. **定放出方式。** 能分阶段的先给一小部分（灰度、内测、少量用户），写明看哪些指标、多久、什么数值就停。
5. **写回滚办法**：怎么退回上一版、要多久、谁来做；数据格式变了的，写明旧版能不能读新数据。
6. **由人放行。** 交付单给负责人看，明确说"放行"才发。

## 规则

- 发布由可重复的构建产生，版本可追溯到确切的源码。（来源：Google SRE 书"发布工程"一章）
- 先发给一小部分，对比新旧两组的指标，再扩大。（来源：SRE Workbook"金丝雀发布"一章）
- 事先定好判定失败的指标和阈值，不在发布中途临时判断。（来源：SRE Workbook"金丝雀发布"一章）
- 回滚要简单、经过演练。（来源：Google SRE 书"发布工程"一章）

## 来源

以下是外部资料，不是实战出处。转正时每条规则要换成或补上一次真实发生的事。

- Beyer B. et al. (eds.) (2016). *Site Reliability Engineering*, ch. 8 "Release Engineering". O'Reilly. https://sre.google/sre-book/release-engineering/
- Beyer B. et al. (eds.) (2018). *The Site Reliability Workbook*, ch. 16 "Canarying Releases". O'Reilly. https://sre.google/workbook/canarying-releases/

<!-- skill-links:start（由 scripts/skill-tree.py 生成，不要手改；关系改 scripts/skill-tree.txt） -->
## 在技能树里的位置

分支：主线·流程 · 层：T3 进阶 · 主要阶段：7 交付 · 状态：草稿（未经实战，不随插件安装）

- 前置：review-triage（草稿，见本仓库 drafts/review-triage/SKILL.md），交来分级后的审查结论（没有做 review-triage 时，直接用 /review 的结论）（推荐先做，没有就在这里补）
- 连招“想法到 PR”第 11/13 招：上一招 review-triage（草稿，见本仓库 drafts/review-triage/SKILL.md）；下一招 gstack `/gstack-ship`
- 正在走连招时：这一招做完，说一句“第几招完成，交出了什么；下一招是什么”，直接进入下一招；下一招要用户拍板、代价大或交付停在 PR 时停下等用户。细则见 `rndstack:start` 同目录的 `combos.md`。
<!-- skill-links:end -->
