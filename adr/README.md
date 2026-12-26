# ADR 索引 · finance2kg

> **状态词表**（DC2 `adr` 档）：`proposed` / `accepted` / `superseded` / `deferred`。
> **登记纪律**：ADR 一经 accepted **不改历史正文**；状态变更以新 ADR + `valid_until` 表达（承上游 append-only 纪律）。
> **决策记录**：每份 ADR 含 `## 决策记录（record_decision 字段映射）` 节，按 [F2K-DECISION-RECORD](../docs/DECISION_RECORD_CONTRACT.md) 十字段回填；汇总见 [DECISION_REGISTRY](../docs/decisions/DECISION_REGISTRY.md)。

| ADR | 决策 | 状态 | 日期 | 一句话 |
|-----|------|------|------|--------|
| [ADR-0001](./ADR-0001-finance2kg-as-downstream-consumer.md) | finance2kg 作为上游治理体系的下游消费仓 | accepted | 2026-12-23 | 自建同构结构、上游零写入、判定表归本仓 |
| [ADR-0002](./ADR-0002-assertion-grading-and-evidence-ledger.md) | 断言分级与证据账本在本仓的落地 | accepted | 2026-12-23 | A/B/C + T1–T4 + E1–E5 三轴，登记集中于 RESEARCH |
| [ADR-0003](./ADR-0003-design-only-delivery-boundary.md) | 仅设计文档的交付边界 | accepted | 2026-12-23 | Step 9 显式登记不适用，无实现条件项计入待办 |
| [ADR-0004](./ADR-0004-namespace-registration.md) | 命名空间登记与前缀分配 | accepted | 2026-12-23 | 稳定 ID 统一 F2K- 前缀，DA-*/BS-* 消歧 |
| [ADR-0005](./ADR-0005-adopt-spec-workflow-validators.md) | 复用上游三校验器与模板 | accepted | 2026-12-23 | Adopt 原件零改动，框架以适配层接入 |
| [ADR-0006](./ADR-0006-git-initialization-and-sanitized-publishing.md) | git 初始化与双仓脱敏发布（C-3 裁决落地） | accepted | 2026-12-26 | 真值仓字节精确永不外推；发布仓 = sanitizer 机械投影为 GitHub 唯一出口 |

## 命名空间

本仓稳定 ID 前缀为 `F2K-`（ADR 的 front-matter `id` = `F2K-ADR-000N`；**文件名与标题沿用 `ADR-000N` 形态**，两者同指一份 ADR）。上游 `ADR-0004~0011` / `DIS-007~010` / `RULE-1~6` / `FWK-ASSERTION` / `FWK-DECISION-RECORD` 属**外部·上游**命名空间，引用时按 DC3 档 2 标注。完整登记表见 [SPEC_PROCESS §5](../SPEC_PROCESS.md)。