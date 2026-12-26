# finance2kg · 金融投研知识工程体系

> **定位**：投研领域知识工程体系（本体 / 数据源 / 抽取打标 / 消歧融合 / 更新迭代 / 版本管理 / 质量评估）的**设计制品集**。
> **交付形态**：仅设计文档，不产出可运行实现（边界见 [ADR-0003](./adr/ADR-0003-design-only-delivery-boundary.md)）。
> **治理**：本仓遵守 `%SPEC_WORKFLOW_ROOT%` 的流程宪法与文档契约，作为**下游消费仓**自维护符合性判定（见 [ADR-0001](./adr/ADR-0001-finance2kg-as-downstream-consumer.md)）。

---

## 1. 快速入口

| 我想看 | 去这里 |
|--------|--------|
| 全套设计 | [spec/finance2kg-knowledge-engineering/DESIGN.md](./spec/finance2kg-knowledge-engineering/DESIGN.md) |
| 调研与外部取证 | [spec/finance2kg-knowledge-engineering/RESEARCH.md](./spec/finance2kg-knowledge-engineering/RESEARCH.md) |
| 实施规格与复用证据 | [spec/finance2kg-knowledge-engineering/IMPLEMENTATION.md](./spec/finance2kg-knowledge-engineering/IMPLEMENTATION.md) |
| 验收清单 | [spec/finance2kg-knowledge-engineering/CHECKLIST.md](./spec/finance2kg-knowledge-engineering/CHECKLIST.md) |
| 本仓流程宪法 | [SPEC_PROCESS.md](./SPEC_PROCESS.md) |
| 知识库索引与版本 | [CODE_WIKI.md](./CODE_WIKI.md) |
| 证据账本 | [docs/M7_EVIDENCE_LOG.md](./docs/M7_EVIDENCE_LOG.md) |
| 待办与状态 | [docs/PROGRESS.md](./docs/PROGRESS.md) |
| 上游符合性判定表 | [docs/COMPLIANCE_TABLE.md](./docs/COMPLIANCE_TABLE.md) |
| 决策索引 | [adr/README.md](./adr/README.md) |
| 独立审查报告 | [docs/audit/INDEPENDENT_PASS_20261223_REPORT.md](./docs/audit/INDEPENDENT_PASS_20261223_REPORT.md) |
| P-018 上游裁决包（尚未提交） | [docs/audit/P018_UPSTREAM_ADJUDICATION_PACKAGE.md](./docs/audit/P018_UPSTREAM_ADJUDICATION_PACKAGE.md) |

## 2. 与上游的关系

上游权威源 = `%SPEC_WORKFLOW_ROOT%`（只读，本仓**零写入**）。本仓不是它的 feature 目录，而是一个**独立的下游消费仓**：

- 规范来源集中于上游（词表、判据、模板、校验器）；
- 符合性判定归本仓（`docs/COMPLIANCE_TABLE.md` 记录本仓与上游当前版本的逐项差异）；
- 上游 `%SPEC_RUNNER_ROOT%` 已 FREEZE，只读存档；新接入一律用 `%SPEC_WORKFLOW_ROOT%\tools\spec_runner\`（≥ 1.11.1）。

## 3. 本仓机械门禁

```powershell
python scripts\dc_validator.py      # DC1-DC6 + R7 声明=重数
python scripts\m7_stats.py          # M7 证据账本表算术 + hits 块对账
python scripts\repo_stats.py        # 派生视图（CODE_WIKI / PROGRESS）与真值源对账
```

三校验器均为上游 `%SPEC_WORKFLOW_ROOT%\scripts\` 的原样复用（零改动，决策见 [ADR-0005](./adr/ADR-0005-adopt-spec-workflow-validators.md)）。

## 4. 目录

```
finance2kg/
├── SPEC_PROCESS.md            本仓流程宪法
├── CODE_WIKI.md               知识库索引 / 版本权威源
├── README.md / VERSION
├── adr/                       架构决策记录（含 record_decision 十字段映射）
├── docs/
│   ├── ASSERTION_EVIDENCE_FRAMEWORK.md   断言分级在本仓的适配层
│   ├── DECISION_RECORD_CONTRACT.md       决策记录契约在本仓的适配层
│   ├── M7_EVIDENCE_LOG.md                证据账本
│   ├── PROGRESS.md                       待办
│   ├── COMPLIANCE_TABLE.md               上游符合性判定表（本仓自维护）
│   └── decisions/DECISION_REGISTRY.md    决策记录登记表
├── scripts/                   三校验器（上游原样复用）
└── spec/
    ├── templates/             四件套模板 + ADR / 决策矩阵模板（上游原样复用）
    └── finance2kg-knowledge-engineering/
        ├── RESEARCH.md  DESIGN.md  IMPLEMENTATION.md  CHECKLIST.md
```

## 5. 回退件

`_backup/` 存放 DESIGN v1.2 改造前的快照（`§9.8` 归位 + front-matter 改造的回退路径），随仓保留以便回滚；它不是受管制品，不进入 DC 契约面。

## 6. 边界声明

- 本仓**不含**任何可运行实现、数据样本或模型产物；所有"已实现"字样均指**设计已定稿**，不指代码存在。
- 外部专业数据源（Wind / iFinD / Choice 等）**只定义接口契约**，未实跑、未取得授权。
- 本仓**零写入** `%SPEC_WORKFLOW_ROOT%` 与 `%SPEC_RUNNER_ROOT%`。