# RnDStack 技能树（文字版）

由 `scripts/skill-tree.py` 从 `scripts/skill-tree.txt` 生成，不要手改。用户说“显示技能树”或第一次在这个项目里用 `rndstack:start` 时，把下面这棵树原样输出。
```text
RnDStack 技能树  61/66（另有草稿 0 个、灰格 0 个）
├─ 入口：start、flow
├─ 主线·流程（从想法到交付的骨架，各阶段由人把关的那一步；灰格 0）
│  ├─ T1 evidence-first
│  ├─ T1 scope-guard
│  ├─ T1 cost-estimate
│  ├─ T2 spike
│  ├─ T2 consolidate-spec
│  ├─ T2 root-cause
│  ├─ T2 review-triage
│  └─ T3 release-gate
├─ 协作与决策（谁来定、人不在时怎么办、假设和变更怎么管；灰格 0）
│  ├─ T1 decision-gate
│  ├─ T1 assumption-ledger
│  ├─ T1 progress-card
│  ├─ T1 glossary
│  ├─ T2 handoff
│  ├─ T2 change-request
│  └─ T2 risk-register
├─ 代理编排（把活交给子代理时怎样切分、并行、验收、止损；灰格 0）
│  ├─ T1 model-routing
│  ├─ T2 delegate-verify
│  ├─ T2 review-panel
│  ├─ T2 long-run-guard
│  └─ T3 merge-arbiter
├─ 研究方法（质疑设计、做实验、对结论负责；灰格 0）
│  ├─ T1 experiment-log
│  ├─ T1 data-provenance
│  ├─ T2 research-question
│  ├─ T2 literature-scan
│  ├─ T2 baseline-first
│  ├─ T2 doubt-to-experiment
│  ├─ T2 verification-gate
│  ├─ T2 stats-check
│  ├─ T2 leakage-check
│  ├─ T2 field-test
│  ├─ T3 negative-result
│  └─ T3 repro-package
├─ 写作与发表（把结果写成报告和论文，投出去再改回来；灰格 0）
│  ├─ T1 figure-from-script
│  ├─ T2 report-writing
│  ├─ T2 bilingual-sync
│  ├─ T3 report-to-paper
│  ├─ T3 latex-report
│  ├─ T3 slides-from-report
│  ├─ T3 submission-check
│  └─ T3 rebuttal
├─ 科研项目（立项、中期、结题、成果；灰格 0）
│  ├─ T1 prior-work-ledger
│  ├─ T2 proposal-draft
│  ├─ T2 metric-plan
│  ├─ T2 research-doc-review
│  ├─ T2 progress-report
│  ├─ T2 test-report
│  ├─ T2 ip-disclosure
│  ├─ T3 milestone-review
│  └─ T3 acceptance-pack
├─ 沉淀与记忆（把经验写成规则，让规则保持新鲜；灰格 0）
│  ├─ T1 session-log
│  ├─ T1 decision-record
│  ├─ T2 incident-review
│  ├─ T2 project-memory
│  ├─ T3 distill
│  └─ T3 skill-audit
└─ 环境与工具（安装、云端、平台和仓库约定；灰格 0）
   ├─ T1 secrets-hygiene
   ├─ T2 cloud-setup
   ├─ T2 platform-install
   └─ T2 repo-bootstrap
```

## 连招的招式

走连招时照这里的顺序。带“草稿”的招式照 `drafts/<名>/SKILL.md` 做并说明是草稿；带“灰格”的还没写，照 `scripts/skill-tree.txt` 里它的一句话说明手工做。

- **想法到 PR**（`mainline`）：start → /office-hours → evidence-first → spike → /autoplan → risk-register → decision-gate → consolidate-spec → pstack poteto-mode → scope-guard → delegate-verify → /review → review-triage → release-gate → /gstack-ship → distill
- **离开再回来**（`relay`）：session-log → handoff → cloud-setup → start
- **用实验回答质疑**（`doubt`）：doubt-to-experiment → baseline-first → experiment-log → stats-check → verification-gate → decision-gate
- **报告到投稿**（`paper`）：literature-scan → report-writing → figure-from-script → report-to-paper → bilingual-sync → research-doc-review → latex-report → submission-check → rebuttal
- **立项到验收**（`project`）：research-question → prior-work-ledger → proposal-draft → metric-plan → progress-report → milestone-review → field-test → test-report → ip-disclosure → acceptance-pack
- **定稿后的新要求**（`revise`）：change-request → review-panel → decision-gate → decision-record → consolidate-spec
- **出错到规则**（`incident`）：root-cause → incident-review → distill → skill-audit
- **并排出几套方案**（`options`）：start → assumption-ledger → evidence-first → delegate-verify → decision-gate → consolidate-spec
- **放手自动做**（`autopilot`）：start → assumption-ledger → cost-estimate → long-run-guard → model-routing → delegate-verify → merge-arbiter → progress-card → session-log → distill
- **一轮实验到可复现**（`experiment`）：data-provenance → baseline-first → experiment-log → leakage-check → stats-check → negative-result → repro-package
- **报告到汇报**（`brief`）：report-writing → figure-from-script → slides-from-report → bilingual-sync
- **新环境新项目**（`bootstrap`）：platform-install → repo-bootstrap → secrets-hygiene → glossary → project-memory → start
