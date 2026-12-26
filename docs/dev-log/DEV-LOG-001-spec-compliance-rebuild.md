# DEV-LOG-001 · finance2kg 合规化改造

> **日期**：2026-12-23
> **范围**：`%F2K_ROOT%` 仓治理层（不涉及可运行实现）
> **性质**：文档批（零可运行实现）

## 1. 缘起

用户指令：「`%SPEC_WORKFLOW_ROOT%` `%SPEC_RUNNER_ROOT%` —— 本框架需要遵守上述规范」。此前 finance2kg 已产出架构设计方案与评审报告两份制品，但两者**未接入**上游治理体系：无 front-matter、无状态词表、无断言分级、无证据账本、无派生视图。

## 2. 关键发现（先记事实）

1. **上游不接收下游制品**。`%SPEC_WORKFLOW_ROOT%` 的 ADR-0006 决策 5 明确：规范来源集中于本仓，**符合性判定表本体归各消费仓**，本仓只提供三列格式与骨架生成器（`scripts/downstream_compliance.py --emit-table`）。`%CPP_HUB_ROOT%` 是该模式的现成先例。
2. **`%SPEC_RUNNER_ROOT%` 已 FREEZE**（只读历史存档，NTFS ACL deny-write），不接收新 session；真值已迁至 `%SPEC_WORKFLOW_ROOT%\tools\spec_runner\`（≥1.11.1）。
3. **三校验器是仓形态无关的**：`dc_validator` 以脚本父目录为仓根、`m7_stats` 固定读 `docs/M7_EVIDENCE_LOG.md`、`repo_stats` 读 `CODE_WIKI.md` / `docs/PROGRESS.md` / `spec/` / `adr/` / `scripts/` / `.pre-commit-config.yaml`。移植后可直接在本仓运行。

## 3. 处置

按用户裁决「在 `%F2K_ROOT%` 自建同构 Spec 结构 + 全量合规」执行：建立 `spec/<feature>/` 四文档管道、ADR 目录、治理 docs、三校验器、上游符合性判定表。

## 4. 取证诚实声明

本轮对外部锚点做了**新一轮原文级取证**（此前仅为摘要级）：ODCS v3.2.0、OpenRefine reconciliation、FIRE 数据集 13/18、RelBench 时间切分、formal-mathfin、OpenMetadata MCP、NVIDIA auto-ontology 六问均取得可 grep 原文引文；其余条目按 [RESEARCH](../../spec/finance2kg-knowledge-engineering/RESEARCH.md) 附录 C 降级为假设区。

## 5. 回退

删除本仓新增的治理层目录与文件即可回退；`金融投研知识工程体系_架构设计方案.md` 与 `设计评审报告_盲区扫描与外部锚点.md` 两份历史制品**未被修改**，保留为版本链快照。