# CODE_WIKI · finance2kg 知识库索引与版本权威源

---

id: F2K-CODE-WIKI
type: framework
version: 1.30
status: active
date: 2026-12-24
depends: [F2K-SPEC-PROCESS]
upstream: null
---

> **定位**：本仓的知识库索引、版本权威源与派生视图载体。**声明 = 机械重数**——本文件 §2.1 的树、§9 的索引行、§10 的 stats 机读块全部由 `scripts\repo_stats.py` 与文件系统对账。
> **上游权威源**：`%SPEC_WORKFLOW_ROOT%\CODE_WIKI.md`（上游仓的同名文件，**不合并**）。本文件是本仓自维护的对应物。

---

## 1. 快速导航

| 我要看 | 去这里 |
|--------|--------|
| 流程宪法 | [SPEC_PROCESS.md](./SPEC_PROCESS.md) |
| 调研与取证 | [spec/finance2kg-knowledge-engineering/RESEARCH.md](./spec/finance2kg-knowledge-engineering/RESEARCH.md) |
| 总体设计 | [spec/finance2kg-knowledge-engineering/DESIGN.md](./spec/finance2kg-knowledge-engineering/DESIGN.md) |
| 实施规格 | [spec/finance2kg-knowledge-engineering/IMPLEMENTATION.md](./spec/finance2kg-knowledge-engineering/IMPLEMENTATION.md) |
| 验收清单 | [spec/finance2kg-knowledge-engineering/CHECKLIST.md](./spec/finance2kg-knowledge-engineering/CHECKLIST.md) |
| 证据账本 | [docs/M7_EVIDENCE_LOG.md](./docs/M7_EVIDENCE_LOG.md) |
| 待办 | [docs/PROGRESS.md](./docs/PROGRESS.md) |
| 上游符合性判定 | [docs/COMPLIANCE_TABLE.md](./docs/COMPLIANCE_TABLE.md) |
| 决策索引 | [adr/README.md](./adr/README.md) |
| 决策登记 | [docs/decisions/DECISION_REGISTRY.md](./docs/decisions/DECISION_REGISTRY.md) |
| 发现日志 | [docs/discoveries/README.md](./docs/discoveries/README.md) |
| 独立审查报告 | [docs/audit/INDEPENDENT_PASS_20261223_REPORT.md](./docs/audit/INDEPENDENT_PASS_20261223_REPORT.md) |
| 独立审查报告（第二轮 · 双基座交叉） | [docs/audit/INDEPENDENT_PASS_20261224_R2_REPORT.md](./docs/audit/INDEPENDENT_PASS_20261224_R2_REPORT.md) |
| 第二轮审查双会话原始输出 | [docs/audit/INDEPENDENT_PASS_20261224_R2_RAW.txt](./docs/audit/INDEPENDENT_PASS_20261224_R2_RAW.txt) |
| 第二轮审查哈希基线 | [docs/audit/INDEPENDENT_PASS_20261224_R2_BASELINE.sha256](./docs/audit/INDEPENDENT_PASS_20261224_R2_BASELINE.sha256) |
| 开发日志 | [docs/dev-log/DEV-LOG-003-independent-pass-r2.md](./docs/dev-log/DEV-LOG-003-independent-pass-r2.md) |
| 进度落档（当前进度快照） | [docs/dev-log/DEV-LOG-004-progress-archive.md](./docs/dev-log/DEV-LOG-004-progress-archive.md) |
| P-018 上游裁决包（已受理并裁定） | [docs/audit/P018_UPSTREAM_ADJUDICATION_PACKAGE.md](./docs/audit/P018_UPSTREAM_ADJUDICATION_PACKAGE.md) |
| 裁决包只读预审报告 | [docs/audit/P018_UPSTREAM_ADJUDICATION_PREREVIEW.md](./docs/audit/P018_UPSTREAM_ADJUDICATION_PREREVIEW.md) |
| 上游哈希基线（2026-12-24） | [docs/audit/UPSTREAM_BASELINE_20261224.sha256](./docs/audit/UPSTREAM_BASELINE_20261224.sha256) |
| 源质量与交叉验证 | [docs/SOURCE_QUALITY_CROSSVALIDATION.md](./docs/SOURCE_QUALITY_CROSSVALIDATION.md) |
| 低密度高噪音源处理 | [docs/NOISY_SOURCE_EXTRACTION.md](./docs/NOISY_SOURCE_EXTRACTION.md) |

## 2. 仓库结构

### 2.1 目录树

```
finance2kg/
├── SPEC_PROCESS.md
├── CODE_WIKI.md
├── README.md
├── LICENSE             （Apache-2.0 模板——发布仓许可证，随投影流转；版权行占位待填）
├── VERSION
├── .pre-commit-config.yaml
├── .gitattributes      （字节精确：全仓禁用行尾转换，ADR-0006）
├── .gitignore          （解释器瞬时产物与下划线临时区兜底）
├── knowledge_base/     （B0 实施产物——A 站子代理派发产出（RPC agent-cli 正式入口），B0 批四件全落位 2026-12-28）
│   ├── ontology/schema/records.json
│   ├── registry/source_registry.json
│   ├── registry/source_registry.schema.json
│   ├── rules/vocab.json
│   ├── rules/quotas.json
│   ├── rules/disambiguation.json
│   ├── versioning/lines.json
│   ├── versioning/releases/
│   │   ├── .gitkeep
│   │   └── 0.1.0-empty/    （M-0 首发：九件自包含快照 + manifest.json + checksum.sha256 共 11 件）
│   ├── manifest.schema.json
│   ├── quality/gates.json
│   ├── quality/gatekeeper.py
│   ├── ddl/l1_canonical.sql        （B1-T01：L1 canonical 九表 DDL——PostgreSQL 17）
│   ├── ddl/self_check.sql          （B1-T01：DDL 自检——九表计数/唯一约束/三时间插桩）
│   ├── pipeline/
│   │   ├── __init__.py
│   │   ├── e1_chunker.py          （B1-T02：Markdown → chunk 转换——页锚强制/无页锚不静默）
│   │   ├── e1_quality.py         （B1-T02：四条强制质检三值判决）
│   │   ├── e1_loader.py          （B1-T02：SQL 幂等生成纯函数层——不依赖 psycopg2）
│   │   ├── e2_roler.py           （B1-T03：E2 规则版角色化——八值枚举）
│   │   └── e3_contract_check.py  （B1-T03：E3 三硬规则机械校验器）
│   ├── extraction/contract_v2.json  （B1-T03：七元组抽取契约——十二顶层键 + hard_rules 声明）
│   ├── metric_spec/.gitkeep
│   └── tests/
│       ├── test_schema.py
│       ├── test_gates.py
│       ├── test_time_fields.py
│       ├── test_registry.py
│       ├── test_versioning.py
│       ├── test_e1_pipeline.py
│       └── test_e2_e3.py
├── .github/workflows/ci.yml   （B0 CI 四项：py_compile / json.tool / unittest / gatekeeper——发布仓唯一运行面）
├── agent-audit/       （子代理审计产物区——AUDIT-T01 第四轮审计报告）
│   └── report.md
├── agent-cards/       （子代理任务卡——agent-cli task 派发接口）
│   └── B0-T01.md
├── _backup/            （回退件：DESIGN v1.2 改造前快照）
├── adr/
│   ├── README.md
│   ├── ADR-0001-finance2kg-as-downstream-consumer.md
│   ├── ADR-0002-assertion-grading-and-evidence-ledger.md
│   ├── ADR-0003-design-only-delivery-boundary.md
│   ├── ADR-0004-namespace-registration.md
│   ├── ADR-0005-adopt-spec-workflow-validators.md
│   ├── ADR-0006-git-initialization-and-sanitized-publishing.md
│   └── ADR-0007-unlock-implementation-and-b0-start.md
├── docs/
│   ├── ASSERTION_EVIDENCE_FRAMEWORK.md
│   ├── DECISION_RECORD_CONTRACT.md
│   ├── M7_EVIDENCE_LOG.md
│   ├── PROGRESS.md
│   ├── COMPLIANCE_TABLE.md
│   ├── IMPLEMENTATION_BATCH_PLAN.md
│   ├── B0_DETAIL_DESIGN.md          （B0 实施级细化设计——DEC-026 施工依据，P-014 解除轮产出）
│   ├── B1_DETAIL_DESIGN.md          （B1 实施级细化设计——学术线抽取批，两项用户裁决 2026-12-29：PostgreSQL 栈 + 任务卡小批量抽取）
│   ├── evidence.svg
│   ├── SOURCE_QUALITY_CROSSVALIDATION.md
│   ├── NOISY_SOURCE_EXTRACTION.md
│   ├── PUBLISHING.md
│   ├── decisions/DECISION_REGISTRY.md
│   ├── dev-log/DEV-LOG-001-spec-compliance-rebuild.md
│   ├── dev-log/DEV-LOG-002-independent-pass.md
│   ├── dev-log/DEV-LOG-003-independent-pass-r2.md
│   ├── dev-log/DEV-LOG-004-progress-archive.md
│   ├── audit/INDEPENDENT_PASS_20261223_TASK.md
│   ├── audit/INDEPENDENT_PASS_20261223_REPORT.md
│   ├── audit/INDEPENDENT_PASS_20261223_RAW.txt
│   ├── audit/INDEPENDENT_PASS_20261223_BASELINE.sha256
│   ├── audit/UPSTREAM_BASELINE_20261224.sha256
│   ├── audit/INDEPENDENT_PASS_20261224_R2_TASK.md
│   ├── audit/INDEPENDENT_PASS_20261224_R2_BASELINE.sha256
│   ├── audit/INDEPENDENT_PASS_20261224_R2_REPORT.md
│   ├── audit/INDEPENDENT_PASS_20261224_R2_RAW.txt
│   ├── audit/INDEPENDENT_PASS_20261228_TASK.md
│   ├── audit/INDEPENDENT_PASS_20261228_BASELINE.sha256
│   ├── audit/INDEPENDENT_PASS_20261228_RAW.txt  （发布面排除——逐字证据档案，脱敏即失真）
│   ├── audit/INDEPENDENT_PASS_20261228_REPORT.md
│   ├── audit/P018_UPSTREAM_ADJUDICATION_PACKAGE.md
│   ├── audit/P018_UPSTREAM_ADJUDICATION_PREREVIEW.md
│   └── discoveries/README.md
├── scripts/
│   ├── dc_validator.py
│   ├── m7_stats.py
│   ├── repo_stats.py
│   └── sanitizer.py
└── spec/
    ├── templates/         （上游六份模板：RESEARCH / DESIGN / IMPLEMENTATION / CHECKLIST / ADR / DECISION_MATRIX）
    └── finance2kg-knowledge-engineering/
        ├── RESEARCH.md
        ├── DESIGN.md
        ├── IMPLEMENTATION.md
        └── CHECKLIST.md
```

> **省略规则**（2026-12-23 补，承异基座独立审查轮发现 F-11）：本树列**受管制品与治理视图**。① 根目录四份历史制品（`金融投研知识工程体系_架构设计方案.md` 及其 `_v1.0` / `_v1.1` 快照、`设计评审报告_盲区扫描与外部锚点.md`）属**历史快照链**，按上游 P-173 补注「存量不追溯回填」不属 DC 契约面，**按设计不入树**；② `scripts/__pycache__/` 为解释器**瞬时产物**（以 `PYTHONDONTWRITEBYTECODE=1` 抑制），**不入树**；③ `spec/templates/` 六份上游模板以目录 + 文件名并列示，不逐份列行；④ `_backup/` 为回退件，已在树中标注；⑤ `.git/` 为版本控制内部状态（2026-12-26 git 化，ADR-0006），**不入树**；⑥ `agent-out/` 为子代理派发证据回收区（RPC agent-cli task 产物留痕，.gitignore 排除、不外发），**不入树**。

## 3. 知识库版本线

本仓**两条版本线解耦**（详见 [SPEC_PROCESS §8](./SPEC_PROCESS.md)）：

| 线 | 语义 | 权威位点 |
|----|------|---------|
| 制品版本线 | 文档自身 vX.Y | 各文件 front-matter `version` |
| 知识库版本线 | `ontology_version` / `snapshot_id` / `pipeline_run_id` / `release_version` | [DESIGN.md](./spec/finance2kg-knowledge-engineering/DESIGN.md) §7.1 |

## 4. 命名空间

见 [SPEC_PROCESS §5](./SPEC_PROCESS.md) 的 DC4 登记表。本仓稳定 ID 前缀统一为 `F2K-`（与上游 `FWK-` / `ADR-` 不重号）。

## 5. 门禁

| 校验器 | 覆盖面 | 命令 |
|-------|-------|------|
| dc_validator | DC1–DC6 + R7（声明 = 重数） | `python scripts\dc_validator.py` |
| m7_stats | M7 账本表算术 + hits 块对账 | `python scripts\m7_stats.py` |
| repo_stats | 派生视图与真值源对账 | `python scripts\repo_stats.py` |
| sanitizer | 发布仓脱敏投影 + 推送门禁（敏感残留零命中才放行） | `python scripts\sanitizer.py` |

## 6. 门禁声明

当前态：spec feature 目录 1 个；ADR 文件 8 份（7 份 ADR + 1 份索引 README）；开发日志 4 篇；校验脚本 4 个；模板 6 份；门禁 hook 3 道；待办条目 40 项；M7 样本 57 行；形态 II 合计 147 处。
视图层合计 36 处（含 discoveries 索引与 evidence.svg 节点——上游命名规则 CODE_WIKI|README|evidence.svg 命中），占形态 II 总量 24%。

## 7. 声明载体说明

| 声明 | 载体 | 真值源 | 校验 |
|------|------|--------|------|
| 制品计数 | 本文件 §6 | 文件系统枚举 | repo_stats |
| feature 树与索引 | 本文件 §2.1 / §9 | `spec/` 目录枚举 | repo_stats |
| 断言计数 | RESEARCH §0 | 全文机械重数 | dc_validator |
| 验收统计 | CHECKLIST §10.1 | 表算术 | dc_validator |
| 核验轮次 | M7 §1 | 样本表 | m7_stats |
| 上游差异 | COMPLIANCE_TABLE | 逐项读数 | 人工 + 上游工具可复核 |

## 8. 变更纪律

承上游：同一文件多次修改**严格串行**；批量编辑后**全覆盖终验 grep（不抽样）**并运行三校验器；**不得手改统计声明**；破坏性操作前备份。

## 9. 文档索引

| 文件 | 版本 | 定位 |
|------|------|------|
| [RESEARCH.md](./spec/finance2kg-knowledge-engineering/RESEARCH.md) | v1.14 | 调研与外部取证（Step 1–2；……v1.7 = P-034 合并调研轮：增 A-46 ~ A-49；v1.8 = 支撑审计轮：§3.3 DA 表补 D9–D11、§4.2 补 BS-10/13/14/15/16；v1.9 = P-035/P-036 待办登记轮：DA-9/DA-10 表述更新；v1.10 = P-035 调研轮：增 A-50 ~ A-52、DA-9 支撑强度升「中」；v1.11 = P-036 调研轮：增 A-53 ~ A-55、DA-10 支撑强度升「中」；v1.12 = P-037 待办登记轮：DA-11 表述更新 + 附录 C 轮注记；v1.13 = P-037 调研轮：增 A-56 ~ A-61、假设区收缩 5 → 2、DA-11 升「中」；v1.14 = P-037 续轮：增 A-62、H3 转不可判定、H7 值域对照增强） |
| [DESIGN.md](./spec/finance2kg-knowledge-engineering/DESIGN.md) | v1.19 | 总体架构设计（Step 3–4；……v1.13 = 引用同步版 7：→ RESEARCH v1.8；v1.14 = 引用同步版 8：→ RESEARCH v1.9；v1.15 = 引用同步版 9：→ RESEARCH v1.10；v1.16 = 引用同步版 10：→ RESEARCH v1.11；v1.17 = 引用同步版 11：→ RESEARCH v1.12；v1.18 = 引用同步版 12：→ RESEARCH v1.13；v1.19 = 引用同步版 13：→ RESEARCH v1.14） |
| [IMPLEMENTATION.md](./spec/finance2kg-knowledge-engineering/IMPLEMENTATION.md) | v1.17 | 实施规格与复用证据（Step 5–6；v1.10 = 引用同步：基于设计 v1.13 / 基于调研 v1.8；v1.11 = 引用同步：基于设计 v1.14 / 基于调研 v1.9；v1.12 = 引用同步：基于设计 v1.15 / 基于调研 v1.10；v1.13 = 引用同步：基于设计 v1.16 / 基于调研 v1.11；v1.14 = 引用同步：基于设计 v1.17 / 基于调研 v1.12；v1.15 = 引用同步：基于设计 v1.18 / 基于调研 v1.13；v1.16 = 引用同步：基于设计 v1.19 / 基于调研 v1.14；v1.17 = 第三轮审查处置：§0 诚实边界读数刷新 + 悬空假设引用改锚 A-32 / A-33 / A-34 + 小节号 2.4） |
| [CHECKLIST.md](./spec/finance2kg-knowledge-engineering/CHECKLIST.md) | v1.18 | 审查验收清单（Step 7–8、10；v1.10 = 引用同步：基于实施 v1.10 / 基于设计 v1.13；v1.11 = 引用同步：基于实施 v1.11 / 基于设计 v1.14；v1.12 = 引用同步：基于实施 v1.12 / 基于设计 v1.15；v1.13 = 引用同步：基于实施 v1.13 / 基于设计 v1.16；v1.14 = git 化轮：已知偏差清单 C-3 / C-9 表述更新；v1.15 = 引用同步：基于实施 v1.14 / 基于设计 v1.17；v1.16 = 引用同步：基于实施 v1.15 / 基于设计 v1.18；v1.17 = 引用同步：基于实施 v1.16 / 基于设计 v1.19；v1.18 = 第三轮审查处置：§1.2 / §1.4 / A-8 / A-9 / §11 读数刷新 + 基于实施 v1.17） |
| [SPEC_PROCESS.md](./SPEC_PROCESS.md) | v1.6 | 本仓流程宪法（v1.3 钉住上游 v1.8.2 / v1.5.0 / v1.13；v1.4 = Step 9 条件性裁剪语义精确化：对当前总纲调研批次任务不适用、总纲定版后按路线图执行细化实施时适用；v1.5 = 第三轮审查处置：§5 命名空间登记表补齐——ADR-0006 / DIS-001~025 / F2K-PUBLISHING / F2K-BATCH-PLAN / 审计三行 / 任务号口径；v1.6 = B0 合规审查修正轮：Step 9/10 转适用态（P-014 解除后两轮漏同步，M7 样本 52）+ 尾部独立审查计数一轮改四轮） |
| [docs/M7_EVIDENCE_LOG.md](./docs/M7_EVIDENCE_LOG.md) | v1.41 | 证据账本（……v1.18 增样本 35 总纲支撑覆盖审计轮；v1.19 增样本 36 设计决策支撑待办登记轮；v1.20 增样本 37 D9 PIT 专项调研轮；v1.21 增样本 38 D10 证据综合层专项调研轮；v1.22 增样本 39 git 初始化与脱敏发布落地轮；v1.23 增样本 40 调研留白收敛待办登记轮；v1.24 增样本 41 P-037 假设区清剿与 DA-11 自证调研轮；v1.25 增样本 42 P-037 续轮（H3 转不可判定 / H7 值域取证）；v1.26 增样本 43 总体任务批次规划轮；v1.27 增样本 44 第三轮异基座审查处置轮；v1.28 增样本 45 P-014 解除登记轮；v1.29 增样本 46 B0-T01 子代理派发轮（A 站 agent-cli 首件，E2 实施期样本）；v1.30 = 样本 46 如实化（1P2：DC 口径冲突修正）+ 形态 II 132；v1.31 增样本 47 第四轮审计轮（AUDIT-T01，A 站子代理 13 PASS / 1 FAIL）；v1.32 增样本 48 P-029 定义修订轮；v1.33 增样本 49 B0-T02 派发实施轮（规则集 + 版本线 + manifest schema；M7 口径注合计数五轮欠账修正）；v1.34 增样本 50 B0-T03 派发实施轮（门禁骨架 + G1-PIT）；v1.35 增样本 51 B0-T04 收官轮（测试补全 + CI + 0.1.0-empty 首发——M-0 达成、P-014 转 done）；v1.36 增样本 52 B0 合规审查修正轮（Step 9 适用态 + 微调留痕补齐 + 快照用例改锚；形态 II 141）；v1.37 增样本 53 B1 启动细化设计轮；v1.38 增样本 54 B1-T01 派发轮（DDL 九表 + S1 首源；细化设计 §9 表数修正）；v1.39 增样本 55 B1-T02 派发轮 + P-040 登记轮（E1 转换质检层；rs-s9ver 第六拦自证 P-040；形态 II 146）；v1.40 增样本 56 B1-T02 收尾补件轮（__init__.py 补件 + .gitignore 负向规则；形态 II 147）；v1.41 增样本 57 B1-T03 派发轮 + 批进度落档轮（E2/E3 机械面全通；存在性断言纪律首次零返工） |
| [docs/PROGRESS.md](./docs/PROGRESS.md) | v1.26 | 待办与任务状态（……v1.14 = P-034 合并调研轮结案：P-034 done，残余边界 5 → 4 条；v1.15 = 设计决策支撑待办登记轮：新增 P-035 / P-036，残余边界 4 → 6 条；v1.16 = P-035 调研轮结案：P-035 done、F2K-DIS-024 转 resolved，残余边界 6 → 5 条；v1.17 = P-036 调研轮结案：P-036 done、F2K-DIS-025 转 resolved，残余边界 5 → 4 条；v1.18 = git 化与脱敏发布轮：P-023 前置更新 + 发布纪律注记（ADR-0006）；v1.19 = P-037 待办登记轮：新增 P-037、三域表增调研留白收敛行；v1.20 = P-037 调研轮结案：P-037 done、调研留白收敛域闭合；v1.21 = P-038 批次规划轮：新增 P-038、三域表增实施批次规划行；v1.22 = 第三轮审查轮：新增 P-039、三域表增独立审查（第三轮）行、状态附注形态显式登记；v1.23 = P-014 解除轮：P-014 转 in-progress（B0 实施启动）；v1.24 = P-029 定义修订轮：多形态独立审查周期化（A 站子代理审计纳入季度回流固定动作）；v1.25 = B0 收官轮：P-014 转 done（B0 退出门禁四项全过、M-0 达成）；v1.26 = P-040 登记轮：版本级联单步脚本化（rs-s9ver 五连犯执行侧根治，M7 样本 54 教训升级、用户裁决）） |
| [docs/COMPLIANCE_TABLE.md](./docs/COMPLIANCE_TABLE.md) | v1.40 | 上游符合性判定表（……v1.13 = 支撑审计轮：DC5 / §5 同步；v1.14 = P-035/P-036 待办登记轮：§6.1 增 F2K-DIS-024/025，残余边界 6 条；v1.15 = P-035 调研轮级联：§3 A 类行 52 条、§6.1 移出 F2K-DIS-024，残余边界 5 条；v1.16 = P-036 调研轮级联：§3 A 类行 55 条、§6.1 移出 F2K-DIS-025，残余边界 4 条；v1.17 = git 化与脱敏发布轮：J-1 / J-2 口径更新、C-3 结案、新增 C-9、DC1 受管面 26；v1.18 = P-037 登记轮级联：DC5 / §5（含 ADR / scripts / progress 计数修正）；v1.19 = P-037 调研轮级联：DC5 / §3（A 类行 61 条 / 假设区行 2 条）；v1.20 = P-037 续轮级联：DC5 / §3（A 类行 62 条 / 外部 57 条）；v1.21 = P-038 批次规划轮级联：DC1 受管面 26 → 27、§5 样本表 43 行 / progress 38；v1.22 = 第三轮审查启动：DC1 受管面 29（任务书入册；原写 28 少计 1——M7 样本 39 起跨轮传播，第三轮审查 F-02 / F-21 检出后修正）；v1.23 = 第三轮审查处置级联：12 处读数刷新 + §7 固定刷新清单采纳；v1.24 = 第三轮收尾：C-9 排除清单 5 → 6 件（RAW 入册）；v1.25 = push 达成轮：J-2 转「按双仓口径满足」（远端重建 SHA-1 后首推 2d87ff3）；v1.26 = P-014 解除轮级联：DC1 受管面 32 / §4 决策 30 条 / §5 视图行与 M7 行读数修正；v1.27 = B0-T01 派发轮级联：§5 样本 46 行；v1.28 = B0-T01 收尾修正轮——两轮漏级联由第四轮审计 AUDIT-T01 检出（样本 47）；v1.29 = AUDIT-T01 处置轮：§5 样本 47 行读数——本行 v1.28 漏同步亦由 rs-s9ver 对账同轮拦截；v1.30 = P-029 定义修订轮：§5 样本 48 行——本行 v1.29 漏同步再次由 rs-s9ver 同轮拦截（机制三连实证，样本 48）；v1.31 = B0-T02 派发轮级联：§5 样本 49 行读数；v1.32 = B0-T03 派发轮级联：§5 样本 50 行读数；v1.33 = B0-T04 收官轮级联：§5 样本 51 行读数；v1.34 = B0 合规审查修正轮级联：§5 样本 52 行读数；v1.35 = B1 启动轮级联：DC1 受管面 33、§5 样本 53 行读数；v1.36 = B1-T01 派发轮级联：DC1 受管面 33、§5 样本 54 行读数——本行 v1.35 漏同步由 rs-s9ver 对账同轮拦截（机制第五拦，样本 54）；v1.37 = P-040 登记轮级联：§5 视图行 progress 40、C-4 最高任务号 P-040——本行 v1.36 漏同步由 rs-s9ver 对账同轮拦截（机制第六拦，恰证 P-040 必要性，样本 55）；v1.38 = B1-T02 派发轮级联：§5 样本 55 行读数；v1.39 = B1-T02 收尾补件轮级联：§5 样本 56 行读数；v1.40 = B1-T03 结案 + 批进度落档轮级联：§5 样本 57 行读数 |
| [docs/IMPLEMENTATION_BATCH_PLAN.md](./docs/IMPLEMENTATION_BATCH_PLAN.md) | v1.4 | 总体任务批次规划（P-038：B0~B6 七批拆解 + 里程碑 M-0 ~ M-6 + 依赖图与准入协议；门禁数值真值源单点于 DESIGN §9.5；实施启动前置链 = 本规划 → P-014 解锁 → B0；v1.1 = 第三轮审查处置：B3 前置交叉引用 §4 → §3 修正；v1.2 = push 达成轮：§5 发布仓 push 行更新为已达成；v1.3 = P-014 解除轮：§0 前置链闭合注记 + §5 衔接行更新；v1.4 = B1-T03 结案轮：新增 §0 批进度登记节——B0 done + M-0 读数 / B1 in-progress（M7 样本 57）） |
| [docs/B0_DETAIL_DESIGN.md](./docs/B0_DETAIL_DESIGN.md) | v1.1 | B0 实施级细化设计（DEC-026 施工依据：目录清单 / 源注册表 schema / 规则集 / 四版本线 / manifest schema / 门禁骨架 / 三时间字段与 G1-PIT 四检查 / tests 与 CI / B0 门禁对账表——P-014 解除轮产出，ADR-0007；v1.1 = B0 合规审查修正轮：两次 schema 微调留痕补齐（诚实边界条款字面执行，M7 样本 52）） |
| [docs/B1_DETAIL_DESIGN.md](./docs/B1_DETAIL_DESIGN.md) | v1.1 | B1 实施级细化设计（学术线抽取批：范围边界 / PostgreSQL 栈运行时（用户裁决 2026-12-29）/ 输入面实态登记（paper_index.db 漂移留痕）/ L1 canonical 九表 DDL / E1–E2 解析管线（直接调用 paper_cli.phase2）/ E3–E4 抽取契约与任务卡小批量（用户裁决）/ G1 门禁真实运行 / S1 源登记 / 小样本实测与 H7 首测 / B1 退出门禁五项映射；v1.1 = §9 表数失配修正（M7 样本 54）） |
| [docs/ASSERTION_EVIDENCE_FRAMEWORK.md](./docs/ASSERTION_EVIDENCE_FRAMEWORK.md) | v1.3 | 断言证据框架适配层（v1.2 增 A-E1 三要素口径；v1.3 = P-026/P-027 落地轮：§2.1–2.4 X 轴四节 + §3 Q 轴与 PROMPT 五维 + §3.1 材料处理轴） |
| [docs/DECISION_RECORD_CONTRACT.md](./docs/DECISION_RECORD_CONTRACT.md) | v1.1 | 决策记录契约适配层 |
| [docs/decisions/DECISION_REGISTRY.md](./docs/decisions/DECISION_REGISTRY.md) | v1.8 | 决策登记汇总（v1.6 增 F2K-DEC-028：总纲写法规范——索引式回写、控制内容膨胀；v1.7 增 F2K-DEC-029：git 化发布纪律；v1.8 增 F2K-DEC-030：解除交付边界进入 B0 实施启动） |
| [docs/audit/INDEPENDENT_PASS_20261223_REPORT.md](./docs/audit/INDEPENDENT_PASS_20261223_REPORT.md) | v1.0 | 异基座独立审查报告（M7 样本 9） |
| [docs/audit/INDEPENDENT_PASS_20261223_TASK.md](./docs/audit/INDEPENDENT_PASS_20261223_TASK.md) | v1.0 | 独立审查任务书 |
| [docs/audit/P018_UPSTREAM_ADJUDICATION_PACKAGE.md](./docs/audit/P018_UPSTREAM_ADJUDICATION_PACKAGE.md) | v1.2 | P-018 上游裁决包（**已受理并裁定**；M7 样本 12 修正轮 / 样本 13 级联终验轮 / 样本 14 裁定落地轮） |
| [docs/audit/P018_UPSTREAM_ADJUDICATION_PREREVIEW.md](./docs/audit/P018_UPSTREAM_ADJUDICATION_PREREVIEW.md) | v1.2 | 裁决包只读预审报告（M7 样本 12 复跑轮 / 样本 13 级联终验轮 / 样本 14 裁定落地轮） |
| [docs/audit/UPSTREAM_BASELINE_20261224.sha256](./docs/audit/UPSTREAM_BASELINE_20261224.sha256) | — | 上游两仓哈希基线（2026-12-24 重新基线；594 文件） |
| [docs/SOURCE_QUALITY_CROSSVALIDATION.md](./docs/SOURCE_QUALITY_CROSSVALIDATION.md) | v1.2 | 源质量分层与交叉验证机制：现状盘点 + 提案（M7 样本 16 调研分析轮；v1.2 = P-026 评审轮**修改后采纳**（DEC-024）；**已落地（2026-12-25 落地轮，M7 样本 26）：适配层 + RESEARCH §2.5 + M7 §6/M10 + 判定表 C-7**） |
| [docs/audit/INDEPENDENT_PASS_20261224_R2_TASK.md](./docs/audit/INDEPENDENT_PASS_20261224_R2_TASK.md) | v1.0 | 异基座独立审查**第二轮**任务书（双基座交叉；审查项 A1–A12） |
| [docs/audit/INDEPENDENT_PASS_20261224_R2_REPORT.md](./docs/audit/INDEPENDENT_PASS_20261224_R2_REPORT.md) | v1.1 | 异基座独立审查**第二轮（双基座交叉）**报告（M7 样本 18；v1.1 = §4.1 形态 II 计数口径修订版） |
| [docs/audit/INDEPENDENT_PASS_20261224_R2_RAW.txt](./docs/audit/INDEPENDENT_PASS_20261224_R2_RAW.txt) | — | 第二轮双会话原始最终输出（逐字保留） |
| [docs/audit/INDEPENDENT_PASS_20261224_R2_BASELINE.sha256](./docs/audit/INDEPENDENT_PASS_20261224_R2_BASELINE.sha256) | — | 第二轮审查前哈希基线（本仓 49 + 上游两仓 594 = 643 行；零改写证明的对照基准） |
| [docs/audit/INDEPENDENT_PASS_20261228_TASK.md](./docs/audit/INDEPENDENT_PASS_20261228_TASK.md) | v1.1 | 异基座独立审查第三轮任务书（opencode 单会话跨轮可比；审查项 A1–A14：批次规划 / git 化脱敏两大专项；v1.1 = 处置：A12.3 模式字面量抽象化（自指修正）） |
| [docs/audit/INDEPENDENT_PASS_20261228_REPORT.md](./docs/audit/INDEPENDENT_PASS_20261228_REPORT.md) | v1.0 | 异基座独立审查第三轮报告（作者侧处置归档：22 条发现逐条裁决 + 零改写证明 + 基线时序缺陷留痕；M7 样本 44） |
| [docs/audit/INDEPENDENT_PASS_20261228_BASELINE.sha256](./docs/audit/INDEPENDENT_PASS_20261228_BASELINE.sha256) | — | 第三轮审查前哈希基线（本仓受管文件 61 行；审查时刻态 = commit 6836799 树；零改写证明的对照基准——初版生成时序缺陷见报告 §5） |
| [docs/dev-log/DEV-LOG-003-independent-pass-r2.md](./docs/dev-log/DEV-LOG-003-independent-pass-r2.md) | — | 开发日志：第二轮双基座交叉审查 + 发现编号命名空间迁移 |
| [docs/dev-log/DEV-LOG-004-progress-archive.md](./docs/dev-log/DEV-LOG-004-progress-archive.md) | — | 开发日志：进度落档（2026-12-24 时点快照） |
| [docs/NOISY_SOURCE_EXTRACTION.md](./docs/NOISY_SOURCE_EXTRACTION.md) | v1.3 | 低密度高噪音源的有效信息提取：去噪 / 压缩 / 增量 / 真伪判别——现状盘点 + 提案（M7 样本 17 调研分析轮；v1.3 = P-027 评审轮**修改后采纳**（DEC-025）；**已落地（2026-12-25 落地轮，M7 样本 26）：适配层 §3.1 + RESEARCH §2.5/附录 C + M7 §7/M11 + 判定表 C-8**） |
| [docs/PUBLISHING.md](./docs/PUBLISHING.md) | v1.2 | 发布仓机制说明（ADR-0006 双仓脱敏投影：占位符表 / 排除清单 / 白名单 / 每轮发布流程；v1.1 = 第三轮审查处置：白名单第 4 串（反斜杠形态）补登记；v1.2 = 第三轮收尾：RAW 原始输出入排除清单（投影门禁 80 残留处置） |
| [finance2kg-knowledge-engineering/](./spec/finance2kg-knowledge-engineering/) | — | feature 目录（四文档管道） |

## 10. 机读声明块（stats）

```stats
{
  "pattern_lib_version": 1,
  "carriers": {
    "living": ["CODE_WIKI.md", "docs/discoveries/README.md"],
    "facade": ["docs/evidence.svg"]
  },
  "patterns": [
    {"id": "P-SPEC-DIRS", "regex": "spec feature 目录 (\\d+) 个", "truth": "fs.spec_feature_dirs", "scope": ["CODE_WIKI.md"]},
    {"id": "P-ADR-FILES", "regex": "ADR 文件 (\\d+) 份", "truth": "fs.adr_files", "scope": ["CODE_WIKI.md"]},
    {"id": "P-DEV-LOGS", "regex": "开发日志 (\\d+) 篇", "truth": "fs.dev_logs", "scope": ["CODE_WIKI.md"]},
    {"id": "P-SCRIPTS", "regex": "校验脚本 (\\d+) 个", "truth": "fs.scripts", "scope": ["CODE_WIKI.md"]},
    {"id": "P-TEMPLATES", "regex": "模板 (\\d+) 份", "truth": "fs.templates", "scope": ["CODE_WIKI.md"]},
    {"id": "P-HOOKS", "regex": "门禁 hook (\\d+) 道", "truth": "fs.hooks", "scope": ["CODE_WIKI.md"]},
    {"id": "P-PROGRESS", "regex": "待办条目 (\\d+) 项", "truth": "fs.progress_tasks", "scope": ["CODE_WIKI.md"]},
    {"id": "P-SAMPLES", "regex": "M7 样本 (\\d+) 行", "truth": "hits.samples", "scope": ["CODE_WIKI.md"]},
    {"id": "P-FORM2-TOTAL", "regex": "形态 II 合计 (\\d+) 处", "truth": "hits.form2_total", "scope": ["CODE_WIKI.md"]},
    {"id": "P-VIEW-TOTAL", "regex": "视图层合计 (\\d+) 处", "truth": "derived.view_layer_total", "scope": ["CODE_WIKI.md"]},
    {"id": "P-VIEW-PCT", "regex": "占形态 II 总量 (\\d+)%", "truth": "derived.view_layer_pct", "scope": ["CODE_WIKI.md"]}
  ],
  "declared": {
    "spec_feature_dirs": 1,
    "adr_files": 8,
    "dev_logs": 4,
    "scripts": 4,
    "templates": 6,
    "hooks": 3,
    "progress_tasks": 40
  },
  "view_layer_samples": [9, 11, 12, 13, 14, 15, 16, 17, 18, 29, 35, 44],
  "doc_registry": [
    {"label": "调研", "path": "spec/finance2kg-knowledge-engineering/RESEARCH.md"},
    {"label": "设计", "path": "spec/finance2kg-knowledge-engineering/DESIGN.md"},
    {"label": "实施", "path": "spec/finance2kg-knowledge-engineering/IMPLEMENTATION.md"},
    {"label": "验收", "path": "spec/finance2kg-knowledge-engineering/CHECKLIST.md"}
  ],
  "facade_baseline": {
    "docs/evidence.svg": {"as_of": "2026-12-29", "values": {"hits.samples": 57, "hits.form2_total": 147, "derived.view_layer_total": 36}}
  },
  "suppress": [],
  "size_policy": {
    "max_bytes": 256000,
    "max_line_chars": 8000,
    "carriers": ["CODE_WIKI.md", "docs/PROGRESS.md", "docs/M7_EVIDENCE_LOG.md"],
    "baseline": []
  }
}
```