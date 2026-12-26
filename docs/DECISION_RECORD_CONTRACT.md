# 决策记录契约 · 本仓适配层

---

id: F2K-DECISION-RECORD
type: framework
version: 1.1
status: active
date: 2026-12-23
depends: [F2K-SPEC-PROCESS]
upstream: %SPEC_WORKFLOW_ROOT%\docs\DECISION_RECORD_CONTRACT.md
---

> **上游权威源**：`%SPEC_WORKFLOW_ROOT%\docs\DECISION_RECORD_CONTRACT.md`（FWK-DECISION-RECORD v1.2），**只读**。本文件是**本仓适配层**，登记十字段在本仓的落点与约束，不复制上游全文。
> **定位承上游**：本契约**不评估决策对错**（那是 REVIEW / 审计的事），**不评估证据强度**（[F2K-ASSERTION](./ASSERTION_EVIDENCE_FRAMEWORK.md) 管），只规范**决策记录的结构字段**。

---

## 1. 十字段 schema（承上游）

| 字段 | 类型 / 约束 | 语义 | 必填 |
|------|------------|------|------|
| category | str ≤100 | 决策类型（本仓枚举：`adr` / `progress_ruling` / `m7_sample` / `compliance_deviation`） | 是 |
| scenario | str ≤5000 | 决策背景——面临什么问题 / 情境 | 是 |
| reasoning | str ≤10000 | 决策论证——为什么这样裁（含替代方案否决） | 是 |
| outcome | str ≤1000 | 决策结果——裁了什么 | 是 |
| confidence | float 0.0–1.0 | 决策置信度 | 是 |
| entities | List[str] | 关联实体（载体 / 模块 / 工具） | 可选 |
| decision_maker | str | 决策主体 | 可选 |
| metadata | Dict | 附加结构化数据（severity 等无损存放处） | 可选 |
| valid_from | datetime | 决策生效时点 | 可选 |
| valid_until | datetime | 决策失效时点（开放决策为 null） | 可选 |

**上游锚点**：字段语义锚定 Semantica `record_decision` 签名，本仓不另造词。

## 2. 本仓落点

| 决策载体 | 落点 | 十字段位置 |
|---------|------|-----------|
| 架构决策 | [adr/](../adr/README.md) 每份 ADR 的 `## 决策记录（record_decision 字段映射）` 节 | 按上游 §2.2 映射表回填 |
| 待办裁决 | [PROGRESS.md](./PROGRESS.md) 的裁决行 | 事项→scenario、依据→reasoning、验收标准→outcome |
| 核验样本 | [M7_EVIDENCE_LOG.md](./M7_EVIDENCE_LOG.md) §1 发现列 | 按上游 §2.1 映射表回填 |
| 汇总登记 | [decisions/DECISION_REGISTRY.md](./decisions/DECISION_REGISTRY.md) | 全仓决策的单一检索面 |

## 3. ADR → record_decision 映射（承上游 §2.2）

| ADR 节 | 目标字段 |
|--------|---------|
| 背景 | scenario |
| 决策 | outcome |
| 论证（含替代方案否决） | reasoning |
| 状态（accepted / superseded） | metadata.status；superseded 时点 → valid_until |
| 修订历史 | CAUSED 边链（版本间） |
| ADR 编号 | metadata.adr_id |

## 4. 本仓附加约束

1. **confidence 不是自我评分**：本仓沿用上游口径，固定 0.9 占位，除非有 E1/E2 级证据支撑更精确的值。
2. **valid_from 必填**：无生效时点的决策视为未完成登记。
3. **superseded 不改历史正文**：新决策以新 ADR + `valid_until` 表达，不回改旧 ADR 正文（承上游 append-only 纪律）。
4. **本仓特有 category**：除上游三类外，本仓使用 `compliance_deviation`（符合性偏离登记，对应 [COMPLIANCE_TABLE](./COMPLIANCE_TABLE.md)）。

## 5. 已知偏离

| 编号 | 偏离 | 理由 |
|------|------|------|
| C-2 | 本仓未复制上游契约全文，改用适配层 + 指针 | 与 AEF 适配层的 C-2 同属一条偏离族（不复制上游全文）；原编号 C-3 与 [COMPLIANCE_TABLE](./COMPLIANCE_TABLE.md) C-3（本仓无 git 版本控制）撞号，已改正 |