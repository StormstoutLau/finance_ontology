# SPEC_PROCESS · finance2kg 仓流程宪法

---

id: F2K-SPEC-PROCESS
type: process-spec
version: 1.6
status: active
date: 2026-12-25
depends: [F2K-ASSERTION, F2K-DECISION-RECORD]
upstream: %SPEC_WORKFLOW_ROOT%\SPEC_PROCESS.md
---

> **本文件定位**：finance2kg 仓的**流程宪法**。它是上游 `%SPEC_WORKFLOW_ROOT%\SPEC_PROCESS.md` 的**下游适配层**——流程主干、文档契约、断言分级、门禁判据全部承自上游，本文件只登记**本仓的具体落点**：目录结构、ID 命名空间、视图载体、核验命令、差异处置。
> **权威源边界**：上游是**词表与判据的来源**；本文件是**符合性判定的落地**。两者不构成"自动继承"关系（承 [源项目·ADR-0006](%SPEC_WORKFLOW_ROOT%/adr/ADR-0006-assertion-framework-dual-copy-authority.md) 决策 5 精神）——本仓的符合性取决于本仓自身的维护过程，由 `docs/COMPLIANCE_TABLE.md` 逐项记录。
> **上游版本钉住**：本仓按上游 `SPEC_PROCESS.md` **v1.8.2**（2026-12-24；E1 行追加 **A-E1 三要素约束**：三要素齐备才可标 E1，缺内容锚不得标 E1）与 `spec/doc-contract/PLAN.md` **v2.1** 适配；断言证据框架 `docs/ASSERTION_EVIDENCE_FRAMEWORK.md` **v1.5.0**（§1 增列 A-E1 本机可复算变体 + §1.1 三要素定义）、决策记录契约 `docs/DECISION_RECORD_CONTRACT.md` **v1.2**、回流登记 `adr/ADR-0006` **v1.13**（附录 A 含 RF-002）、A-E1 变体裁定 `adr/ADR-0012` **v1.1**（`accepted`，受理批 P-190）——**上述六项即本仓钉住值全集**（逐项读数见 [判定表 §0](./docs/COMPLIANCE_TABLE.md)）；上游版本变更时须同批复核本文件（升级触发：上游版本行变动 > 本仓 `upstream` 钉住值）。

---

## 0. 十步流程（承上游，本仓落点）

上游定义 5 阶段 × 10 步（调研 1–2 → 设计 3–4 → 实施 5–6 → 验收 7–8 → 实现 9–10），偶数步为 Review 门禁。本仓按同一主干执行，**裁剪声明**如下：

| Step | 上游动作 | 本仓落点 | 裁剪理由 |
|------|---------|---------|---------|
| 1 | 调研取证 | [RESEARCH.md](./spec/finance2kg-knowledge-engineering/RESEARCH.md) §1–§3 | — |
| 2 | 调研 Review（门禁） | RESEARCH §4 + 断言统计表 + 假设区分离 | — |
| 3 | 设计 | [DESIGN.md](./spec/finance2kg-knowledge-engineering/DESIGN.md) §1–§9 | — |
| 4 | 设计 Review（门禁） | DESIGN §10 + 命名空间登记 | — |
| 5 | 实施文档 | [IMPLEMENTATION.md](./spec/finance2kg-knowledge-engineering/IMPLEMENTATION.md) | **本仓止于此**：交付形态 = 仅设计文档 |
| 6 | 实施 Review（门禁） | IMPLEMENTATION §10 + §11 外部复用证据（DC6 五节） | — |
| 7 | 验收 | [CHECKLIST.md](./spec/finance2kg-knowledge-engineering/CHECKLIST.md) §1–§9 | — |
| 8 | 验收 Review（门禁） | CHECKLIST §10 验收统计 | — |
| 9 | 实现（编码） | **适用（2026-12-28 起实施态）**——B0 批落地：knowledge_base/ 数据面骨架 + quality/ 门禁面（gatekeeper 三子命令 + G1-PIT）+ tests/ 64 用例 + release 0.1.0-empty（M-0 达成，P-014 done） | 旧裁剪已解除（用户裁决 2026-12-28，[ADR-0007](./adr/ADR-0007-unlock-implementation-and-b0-start.md) 取代 [ADR-0003](./adr/ADR-0003-design-only-delivery-boundary.md) 交付形态条款）+ DEC-026 细化设计前置（施工依据 = [B0_DETAIL_DESIGN](./docs/B0_DETAIL_DESIGN.md)，不得按 DESIGN 正文直接施工） |
| 10 | 实现审计 | CHECKLIST §10 ADD 审计档 + B0 实施面审计 | 审计对象自 2026-12-28 起回到**代码与制品双面**（Step 9 适用态同步）：B0 期已运行面 = 主控独立终验（sha256 逐字节对账）+ 64 unittest + verify-manifest + CI 四步（发布仓 GitHub Actions 首跑 success）；此前为「制品与门禁读数」单面 |

> **裁剪纪律**：Step 9 的「不适用」曾是**显式登记的条件性裁剪**（仅设计文档交付边界期，2026-12-24 至 2026-12-27），不是遗漏；**该裁剪已于 2026-12-28 随用户裁决（ADR-0007）解除**——前置 = 用户解除边界 + 实施级细化设计先行（[P-014](./docs/PROGRESS.md) done / [DEC-026](./docs/decisions/DECISION_REGISTRY.md)）全部满足，Step 9 转入**适用态**（B0 批四件落位、退出门禁四项全过、M-0 达成）；Step 10 的审计对象同步从「制品与门禁读数」回到**代码与制品双面**。本注记与十步表 Step 9/10 行、尾部三原则区为同批绑定面（M7 样本 52 修正——此前 P-014 解除轮与 B0 收官轮两轮未同步本面，用户合规问询检出）。

## 1. 目录结构（本仓形态）

```
finance2kg/
├── SPEC_PROCESS.md        本文件（流程宪法）
├── CODE_WIKI.md           知识库索引 + 版本权威源
├── README.md  VERSION
├── adr/                   ADR-0001 ~ ADR-0005（id = F2K-ADR-000N）+ README 索引
├── docs/
│   ├── ASSERTION_EVIDENCE_FRAMEWORK.md
│   ├── DECISION_RECORD_CONTRACT.md
│   ├── M7_EVIDENCE_LOG.md
│   ├── PROGRESS.md
│   ├── COMPLIANCE_TABLE.md
│   ├── audit/             独立审查任务书 / 报告 / 哈希基线
│   ├── dev-log/           开发日志（DEV-LOG-001~）
│   ├── discoveries/       发现日志（F2K-DIS-001~）
│   └── decisions/DECISION_REGISTRY.md
├── scripts/               dc_validator.py / m7_stats.py / repo_stats.py
└── spec/
    ├── templates/         四件套 + ADR + 决策矩阵模板
    └── finance2kg-knowledge-engineering/
        ├── RESEARCH.md  DESIGN.md  IMPLEMENTATION.md  CHECKLIST.md
```

**spec/<feature>/ 四文档管道**：`RESEARCH.md` → `DESIGN.md` → `IMPLEMENTATION.md` → `CHECKLIST.md`。文件名沿用上游模板与上游 38 个 feature 目录的实际形态（`RESEARCH.md` 等），而非 DC1 举例的 `<FEATURE>_<DOCTYPE>.md` 大写下划线形——差异登记见 [COMPLIANCE_TABLE](./docs/COMPLIANCE_TABLE.md) C-1；全局唯一性由 front-matter `id` 承载（`dc_validator` M3 按 id 判重，不按文件名）。

## 2. 文档契约（DC1–DC6）承上游

DC1–DC6 全文见上游 `%SPEC_WORKFLOW_ROOT%\spec\doc-contract\PLAN.md` §1，**本仓不改判据，只登记落点**：

| 契约 | 本仓落点 | 机械执行 |
|------|---------|---------|
| DC1 七字段 front-matter | 本仓全部受管文档 | `dc_validator` M2 |
| DC2 状态词表 | 同上；`design` 二档（id 含 CHECKLIST 段） | `dc_validator` M2 |
| DC2.1 任务态四取值 | `docs/PROGRESS.md` 状态列 | 人工（Layer-0） |
| DC3 引用四档 | 全仓；本地路径一律行内代码或档 4 标注 | `dc_validator` M5 |
| DC4 命名空间登记 | 本文件 §5 | `dc_validator` M3 |
| DC5 版本引用一致性 | 四件套头部「基于…」行 | `dc_validator` M6 |
| DC6 实施复用证据五节 | IMPLEMENTATION §11 | `dc_validator` M7（上游按 P≥187 触发，本仓编号独立，见 COMPLIANCE_TABLE C-4） |

### 2.1 DC1 本仓补充约定

- 围栏位于文件**前 10 行内**（承上游 `FM_WINDOW = 10`），沿用「H1 标题后置」形态。
- `upstream` 字段语义：本仓为权威源 → `null`；本仓为上游副本/适配层 → 指向上游绝对路径。
- 受管面 = `spec/**` 与 `adr/**` 与 `docs/**` 的本仓制品；历史快照件（`*_v1.0.md` / `*_v1.1.md`）**不入 DC 契约面**（承上游 P-173 补注"存量不追溯回填"）。

## 3. 断言与证据（承 FWK-ASSERTION，本仓适配）

上游 `%SPEC_WORKFLOW_ROOT%\docs\ASSERTION_EVIDENCE_FRAMEWORK.md` 为**权威源**；本仓适配层见 [docs/ASSERTION_EVIDENCE_FRAMEWORK.md](./docs/ASSERTION_EVIDENCE_FRAMEWORK.md)。要点：

- **三级断言**：A 事实类（须 URL + 可 grep 原文引文）/ B 推断类（须显式推理链 + 依赖源各自 A 级证据）/ C 判断类（须 rationale + 假设声明）。
- **双源规则**：阻断性断言须 ≥2 独立来源，否则标 `[单源-待二核]`。
- **来源分层 T1–T4**：T1 一手权威 / T2 二手权威 / T3 社区 / T4 转述。T4 数字必须回溯 T1/T2，否则降级。
- **取证分级 E1–E5**：E1 可重放命令（**A-E1 变体须三要素齐备**，见 [断言证据框架适配层](./docs/ASSERTION_EVIDENCE_FRAMEWORK.md) §1 与 RESEARCH §2.4）/ E2 运行时脚本 / E3 静态读码（绑 commit）/ E4 盲区扫描 / E5 推测（禁止入结论）。
- **统计声明 = 机械重数**：RESEARCH §0 断言统计表由 `dc_validator` M4（R7）对账；CHECKLIST §10.1 验收统计同样对账。

## 4. 决策记录（承 FWK-DECISION-RECORD）

十字段契约（category / scenario / reasoning / outcome / confidence / entities / decision_maker / metadata / valid_from / valid_until）见上游 `%SPEC_WORKFLOW_ROOT%\docs\DECISION_RECORD_CONTRACT.md`；本仓适配层见 [docs/DECISION_RECORD_CONTRACT.md](./docs/DECISION_RECORD_CONTRACT.md)。本仓落点：

- ADR 每份含 `## 决策记录（record_decision 字段映射）` 节，按上游 §2.2 映射表回填十字段。
- 汇总登记见 [docs/decisions/DECISION_REGISTRY.md](./docs/decisions/DECISION_REGISTRY.md)。

## 5. 命名空间登记（DC4）

**仅跨文档复用的稳定 ID 入册**；实例级编号（断言 A/B/C、取证 E1–E5、假设 H#、样本号、逐项修订编号）不入册。

| 命名空间 | 状态 | 说明 |
|---------|------|------|
| F2K-SPEC-PROCESS | 本仓库 | 本文件 |
| F2K-ASSERTION | 本仓库 | 断言框架适配层 |
| F2K-DECISION-RECORD | 本仓库 | 决策记录契约适配层 |
| F2K-M7 | 本仓库 | 证据账本 |
| F2K-ADR-0001~0006 | 本仓库 | 本仓架构决策记录（文件名与标题沿用 `ADR-000N` 形态，见 C-1；front-matter `id` = `F2K-ADR-000N`） |
| F2K-RULE-1~6 | 本仓库 | Review 独立性规则的本仓称谓——散文中一律称 `F2K-RULE-N`（见 §6 与 §6.1） |
| F2K-CODE-WIKI / F2K-PROGRESS / F2K-COMPLIANCE-TABLE / F2K-DECISION-REGISTRY | 本仓库 | 派生视图与登记载体（索引 / 待办 / 判定表 / 决策登记） |
| F2K-SOURCE-QUALITY | 本仓库 | 源质量分层与交叉验证机制的分析与提案载体（`docs/SOURCE_QUALITY_CROSSVALIDATION.md`） |
| F2K-NOISY-SOURCE-EXTRACTION | 本仓库 | 低密度高噪音源的有效信息提取：分析与提案载体（`docs/NOISY_SOURCE_EXTRACTION.md`） |
| F2K-PUBLISHING | 本仓库 | 发布仓机制说明（`docs/PUBLISHING.md`，ADR-0006 双仓脱敏投影） |
| F2K-BATCH-PLAN | 本仓库 | 总体任务批次规划（`docs/IMPLEMENTATION_BATCH_PLAN.md`，P-038） |
| F2K-DIS-001~025 | 本仓库 | 发现日志登记号（`docs/discoveries/README.md`）——2026-12-24 由上游 `DIS-` 序列迁入本仓 `F2K-` 前缀命名空间（处置见判定表 C-6） |
| F2K-AUDIT-TASK-20261223 / F2K-AUDIT-REPORT-20261223 | 本仓库 | 异基座独立审查轮的任务书与报告（`docs/audit/`） |
| F2K-AUDIT-TASK-20261224-R2 / F2K-AUDIT-REPORT-20261224-R2 | 本仓库 | 异基座独立审查**第二轮（双基座交叉）**的任务书与报告（`docs/audit/`） |
| F2K-AUDIT-TASK-20261228 / F2K-AUDIT-REPORT-20261228 | 本仓库 | 异基座独立审查**第三轮**的任务书与报告（`docs/audit/`） |
| F2K-AUDIT-P018-PACKAGE / F2K-AUDIT-P018-PREREVIEW | 本仓库 | P-018 上游裁决包与其只读预审报告（`docs/audit/`） |
| finance2kg-knowledge-engineering-RESEARCH / -DESIGN / -IMPLEMENTATION / -CHECKLIST | 本仓库 | 本仓 feature 四文档的稳定 id（文件名沿用上游形态，见 C-1） |
| P-001~ | 本仓库 | PROGRESS 任务编号（实例级任务号，无 `F2K-` 前缀——沿用建仓形态，与 ADR 文件名沿用上游形态同理，见 C-1） |
| F2K-DEC-001~ | 本仓库 | 决策记录登记号 |
| ADR-0004~0012 / DIS-007~010 / FWK-ASSERTION / FWK-DECISION-RECORD | 外部·上游 | `%SPEC_WORKFLOW_ROOT%`，本仓引用时按 DC3 档 2 标注；上游 `DIS-` 序列自 007 起（001–006 留源项目）⇒ 本仓发现日志已于 2026-12-24 迁至 `F2K-DIS-` 前缀、不再占用该序列（见判定表 C-6） |
| RULE-1~6 | 外部·上游 | 上游规则编号；本仓 §6.1 机器块按上游 `m7_stats` 契约**固定序列化为** `RULE-N` 字面量——该字面量是契约要求的序列化形式，**不是本仓命名空间占用**，散文一律称 `F2K-RULE-N` |
| A/B/C / E1–E5 / H# / B# / 样本号 | 实例级 | 不入登记表 |

## 6. Review 独立性规则 F2K-RULE-1~6

承上游规则（上游编号 `RULE-1~6`），改写为本仓可执行形态；**本仓称谓 = `F2K-RULE-N`**（机器块内的固定字面量 `RULE-N` 是契约要求的序列化形式，见 §6.1）：

| 编号 | 规则 | 本仓执行形态 |
|------|------|-------------|
| F2K-RULE-1 | 评审者不得是被评制品的作者 | 评审轮次须由独立会话执行；本仓当前由异基座会话复核 |
| F2K-RULE-2 | 先取证后判断 | 断言先取证再分级；无证据不得入正文 |
| F2K-RULE-3 | 反对意见必须书面留存 | 评审结论逐条落 M7 账本样本行 |
| F2K-RULE-4 | 复核者异构 | 复核须换模型/基座，不得同基座自审（**本仓已执行两轮**：2026-12-23 单基座异构独立 pass，见 [M7 样本 9](./docs/M7_EVIDENCE_LOG.md)；2026-12-24 **双基座交叉**（会话 A = DeepSeek 系 ⇒ 跨轮可比；会话 B = GLM 系 ⇒ 跨基座交叉），见 [M7 样本 18](./docs/M7_EVIDENCE_LOG.md)） |
| F2K-RULE-5 | 独立 pass | 制品定稿后由独立 pass 复跑三校验器并逐项对账（**本仓已执行两轮**：见 [M7 样本 9](./docs/M7_EVIDENCE_LOG.md) 与 [M7 样本 18](./docs/M7_EVIDENCE_LOG.md)） |
| F2K-RULE-6 | 审计项 ↔ 证据双向映射 | CHECKLIST §10 ADD 审计档逐项绑定证据等级 |

### 6.1 规则机读块（rules）

> 下块是 RULE-1~6 的**机器可读形态**（承上游 P-185）：每条规则必须声明**判据**、**承载门禁**与**替代纪律**；承载门禁的取值必须是 `.pre-commit-config.yaml` 中的 hook id 或「无」（即 Layer-0 纪律承载，无机械底座）。由 `python scripts\m7_stats.py` 对账。
> **编号体系**：机器块内必须写固定字面量 `RULE-1~6`（契约要求）；散文中为与上游区分，一律写 `F2K-RULE-N`。两者同指一组规则。

```rules
[
{id: RULE-1, 判据: "评审者不得是被评制品的作者", 承载门禁: 无, 替代纪律: "评审轮次由独立会话执行，评审记录写入 M7 样本行", 拦截记录: [{日期: 2026-12-23, feature: finance2kg, 事故摘要: "建仓轮无违反记录，作为基线登记"}]},
{id: RULE-2, 判据: "先取证后判断，无证据不得入正文结论", 承载门禁: dc-validator, 替代纪律: "断言分级 A/B/C 与假设区隔离", 拦截记录: [{日期: 2026-12-23, feature: finance2kg, 事故摘要: "建仓轮无违反记录，作为基线登记"}]},
{id: RULE-3, 判据: "反对意见与发现必须书面留痕，不得只在对话中出现", 承载门禁: m7-stats, 替代纪律: "M7 样本登记表与形态 II 分桶", 拦截记录: [{日期: 2026-12-23, feature: finance2kg, 事故摘要: "建仓轮无违反记录，作为基线登记"}]},
{id: RULE-4, 判据: "复核者须与生成端异构，不得同基座自审", 承载门禁: 无, 替代纪律: "异基座独立 pass——2026-12-23 由 opencode CLI 独立会话（opencode/deepseek-v4.1-flash-free，DeepSeek 系，与生成端 MiniMax 系异基座）执行，任务书 docs/audit/INDEPENDENT_PASS_20261223_TASK.md，留痕见 M7 样本 9；2026-12-24 升级为双基座交叉（会话 A 同基座⇒跨轮可比，会话 B openrouter/z-ai/glm-5 跨基座），任务书 docs/audit/INDEPENDENT_PASS_20261224_R2_TASK.md，留痕见 M7 样本 18", 拦截记录: [{日期: 2026-12-23, feature: finance2kg, 事故摘要: "建仓轮无违反记录，作为基线登记"}, {日期: 2026-12-23, feature: finance2kg, 事故摘要: "首轮制品无异基座复核，RULE-4 未满足；2026-12-23 补做独立 pass，发现 17 条（2P1+15P2）并全部处置"}, {日期: 2026-12-24, feature: finance2kg, 事故摘要: "单基座单轮不足以支撑跨基座交叉结论；2026-12-24 补做双基座交叉 pass，发现 22 条 P2 与 6 条 P3 并全部处置"}]},
{id: RULE-5, 判据: "制品定稿后由独立 pass 复跑三校验器并逐项对账", 承载门禁: repo-stats, 替代纪律: "声明等于机械重数，视图与真值源对账——2026-12-23 独立 pass 已只读复跑三校验器（dc_validator / m7_stats / repo_stats 均 exit 0）并逐项对账，结果见 M7 样本 9", 拦截记录: [{日期: 2026-12-23, feature: finance2kg, 事故摘要: "建仓轮无违反记录，作为基线登记"}]},
{id: RULE-6, 判据: "审计项与证据双向映射，每个审计项至少绑定一条 E1 至 E4 证据", 承载门禁: m7-stats, 替代纪律: "CHECKLIST 第 8 节 ADD 审计矩阵，E5 禁止进入结论", 拦截记录: [{日期: 2026-12-23, feature: finance2kg, 事故摘要: "建仓轮无违反记录，作为基线登记"}]}
]
```

## 7. 派生视图与门禁

| 视图 | 载体 | 真值源 | 校验 |
|------|------|--------|------|
| 知识库索引 / 版本 | [CODE_WIKI.md](./CODE_WIKI.md) | 文件系统 + front-matter | `repo_stats` |
| 待办与状态 | [docs/PROGRESS.md](./docs/PROGRESS.md) | 人工裁决面（DC2.1） | `repo_stats` |
| 证据账本 | [docs/M7_EVIDENCE_LOG.md](./docs/M7_EVIDENCE_LOG.md) | 样本表 + 分桶表 | `m7_stats` |
| 符合性判定 | [docs/COMPLIANCE_TABLE.md](./docs/COMPLIANCE_TABLE.md) | 人工 + 上游读数 | 人工（上游 `downstream_compliance.py` 可复核） |

**核验命令**（PowerShell，仓根执行）：

```powershell
python scripts\dc_validator.py
python scripts\m7_stats.py
python scripts\repo_stats.py
```

> **读数口径**：`dc_validator` 的「文件数」= 全仓 `.md` **扫描面**（含 `spec/templates/` 六份上游模板与历史快照件）；「结果数」= 实际判定数，其余为 `skip`（无 front-matter 的存量件 + 模板占位表）。**skip ≠ 违规**。

**修改纪律（承上游禁令）**：同一文件多次修改**必须严格串行**；批量编辑后须**全覆盖终验 grep（不得抽样）**并运行三校验器；不得手改统计声明（声明 = 机械重数）；破坏性操作前备份。

## 8. 版本线

本仓**两条版本线解耦**：

| 线 | 语义 | 载体 |
|----|------|------|
| 制品版本线 | 文档自身的 vX.Y | 各文件 front-matter `version` |
| 知识库版本线 | 本体 / 快照 / 管线 / 发布 | DESIGN §7.1 四条版本线（`ontology_version` / `snapshot_id` / `pipeline_run_id` / `release_version`） |

## 9. 边界与诚实声明

- 本仓**零写入** `%SPEC_WORKFLOW_ROOT%` 与 `%SPEC_RUNNER_ROOT%`。
- 上游 `%SPEC_RUNNER_ROOT%` 已 FREEZE（只读存档），新接入走 `%SPEC_WORKFLOW_ROOT%\tools\spec_runner\`（≥ 1.11.1，含 step-gate / verify-anchor）。
- 本仓 `Step 9` **已转入适用态**（2026-12-28 用户裁决 ADR-0007 解除旧裁剪；B0 批四件落位、退出门禁四项全过、M-0 达成、P-014 done——见 §0 十步表与裁剪纪律注；旧「条件性裁剪」文本已于 M7 样本 52 修正轮同步更新）。
- 本仓已完成**四轮独立审查**（三形态：① 2026-12-23 opencode CLI 独立会话 `opencode/deepseek-v4.1-flash-free`，发现 17 条（2P1 + 15P2）+ 5 P3 观察（样本 9）；② 2026-12-24 双基座交叉（同基座会话 + 独立基座 `openrouter/z-ai/glm-5`，互不可见），22 条 P2 + 6 P3 观察（样本 18）；③ 2026-12-28 第三轮同基座跨轮可比审查，22 条发现全处置（样本 44）；④ 2026-12-28 A 站子代理机械审计 AUDIT-T01——RPC agent-cli 正式派发通道第四基座形态，13 PASS / 1 FAIL（样本 47））。各轮审查前后零改写（SHA-256 比对 / git 工作树对账），逐条裁决处置见 [M7 证据账本](./docs/M7_EVIDENCE_LOG.md)；多形态周期化已挂 P-029（季度回流固定动作，P-015 窗口）。
- 本仓断言的外部证据等级**整体偏低**：多数外部锚点仅达摘要级，已按 [RESEARCH](./spec/finance2kg-knowledge-engineering/RESEARCH.md) §0 与附录 C 降级处理。