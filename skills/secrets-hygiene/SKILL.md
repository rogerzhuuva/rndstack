---
name: secrets-hygiene
description: RnD：秘密不进仓库。写配置、提交代码、分享日志前，确认密钥、令牌、密码和内部地址不进仓库和公开材料；一旦泄漏，先作废再清理。用户说"这个 key 放哪""不小心提交了密码"时使用。
---

# 秘密不进仓库

> 未经实战：下面的规则取自外部资料，还没在真实项目里用过。照着做，把不合用的地方记进会话记录；用过之后按 rndstack:distill 把出处换成实战里发生的事，用不上的规则删掉，再去掉这一行。

## 为什么

提交进 git 的秘密，删掉文件也还在历史里；推到公开仓库后几分钟内就可能被自动扫描拿走。最可靠的办法是不让它进去，其次是泄漏后立刻让它失效。

## 做法

1. **秘密放在仓库外**：环境变量、本地不提交的配置文件或密钥管理服务。仓库里只放示例文件（如 `.env.example`），值写占位符。
2. **忽略文件先写好。** 新项目一开始就把 `.env`、密钥文件、本地配置写进 `.gitignore`。
3. **提交前扫描。** 用扫描工具（如 gitleaks）做提交前钩子或 CI 检查，扫到就拒绝提交。
4. **日志和截图也查。** 分享报错、日志、截图、对话记录之前，搜一遍令牌和内部地址。
5. **泄漏后的顺序**：先在发放方作废或轮换这个秘密；再查它被用过没有；最后才清理历史（重写历史并强推，通知协作者重新克隆）。

## 规则

- 秘密不硬编码、不进版本库，集中存放并控制访问。（来源：OWASP 秘密管理备忘单）
- 秘密要能轮换，泄漏后立即作废。（来源：OWASP 秘密管理备忘单）
- 已推送的秘密视为已泄漏，先作废再清理历史；只删文件不够。（来源：GitHub 文档"从仓库中删除敏感数据"）
- 在提交前和 CI 中自动扫描。（来源：gitleaks 项目文档）

## 来源

以下是外部资料，不是实战出处。有了实战经验后，每条规则要换成或补上一次真实发生的事。

- OWASP Cheat Sheet Series: Secrets Management. https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html
- GitHub Docs: Removing sensitive data from a repository. https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository
- gitleaks. https://github.com/gitleaks/gitleaks

<!-- skill-links:start（由 scripts/skill-tree.py 生成，不要手改；关系改 scripts/skill-tree.txt） -->
## 在技能树里的位置

分支：环境与工具 · 层：T1 被动 · 主要阶段：全程

- 连招“新环境新项目”第 3/6 招：上一招 `rndstack:repo-bootstrap`；下一招 `rndstack:glossary`
- 正在走连招时：这一招做完，说一句“第几招完成，交出了什么；下一招是什么”，直接进入下一招；下一招要用户拍板、代价大或交付停在 PR 时停下等用户。细则见 `rndstack:start` 同目录的 `combos.md`。
<!-- skill-links:end -->
