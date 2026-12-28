---
id: F2K-AUDIT-TASK-20261228
type: design
version: 1.1
status: verified
date: 2026-12-28
depends: [F2K-SPEC-PROCESS, F2K-M7]
upstream: null
---

# 独立审查任务书 · 异基座独立 pass · 第三轮（2026-12-28）

> **任务书性质**：本文件是交给**独立审查会话**的唯一指令载体。审查者**不是**被评制品的作者。
> **执行方**：opencode CLI 独立会话（异基座：opencode/deepseek-v4.1-flash-free，与第一轮 2026-12-23、第二轮会话 A 同基座 ⇒ **跨轮可比**）。**不得**引用、复述或以「前轮已发现」为由回避问题；按本轮制品状态独立判定。
> **审查模式**：**只读**——禁止写入、修改、删除任何文件；禁止修复问题；禁止「顺手帮忙」；**禁止 git add / git commit / git push**（本仓已 git 化，任何写索引操作均属违规）。
> **产出**：结构化发现清单，写入审查会话的**最终回答**（**不落盘到本仓**；由作者侧逐条裁决后登记进 [M7 证据账本](../M7_EVIDENCE_LOG.md)）。
> **本轮背景**：第二轮（2026-12-24，双基座交叉）发现 22P2 + 6P3，已全部处置。此后本仓发生了**结构性变更**：① git 化与双仓脱敏发布落地（[ADR-0006](../../adr/ADR-0006-git-initialization-and-sanitized-publishing.md)、[PUBLISHING.md](../PUBLISHING.md)、`scripts/sanitizer.py`、.gitattributes/.gitignore）；② 假设区清剿 + DA-11 自证两轮调研（M7 样本 41 / 42：外部 A 级 62 条、假设区收缩 5 → 2、DA 表 11/11 有支撑或自证）；③ 总体任务批次规划产出（[IMPLEMENTATION_BATCH_PLAN.md](../IMPLEMENTATION_BATCH_PLAN.md)，P-038，M7 样本 43）。**本轮重点是这三个新增面与其登记闭合**。

## 0. 硬约束（违反即本轮无效）

1. **只读**：不得创建、修改、删除任何文件；不得执行任何写盘命令（含输出重定向、Set-Content、Out-File、写脚本落盘、`m7_stats.py --write`、`sanitizer.py` 投影生成、git add/commit）。**例外仅限**：设环境变量 PYTHONDONTWRITEBYTECODE=1。
2. **零写入上游**：%SPEC_WORKFLOW_ROOT% 与 %SPEC_RUNNER_ROOT% 是只读上游，禁止写入。
3. **每条发现必须有原文引文**：文件绝对路径 + 行号 + 可 grep 的逐字原文。**没有原文引文的一般性评论不要写进发现清单**。
4. **不得修复**：发现即报告，处置由作者侧裁决。
5. **不得跳过审查项**：A1–A14 每一项都必须给出结论。
6. **不判定面要老实标**：因规则不适用（如 DC6 只前向作用域、DC5 不判定面）而不能判定的，必须标「不适用」并引用判据原文行号，**不得报成「通过」，也不得报成「违规」**。
7. **风格偏好单独放**：不违反判据的改进建议放 §4.5「观察」，级别固定 P3。
8. **声明 = 机械重数**：凡核对计数类声明，请**实际枚举 / 实际重数**，不要照抄声明值自证。

## 1. 被评制品（绝对路径）

| 编号 | 文件 | 说明 |
|---|---|---|
| T1 | %F2K_ROOT%\spec\finance2kg-knowledge-engineering\RESEARCH.md | 调研与断言分级（A 62 / B 10 / 假设区 2） |
| T2 | %F2K_ROOT%\spec\finance2kg-knowledge-engineering\DESIGN.md | 总体设计（重点：§9.5 实施路线 / §9.6 风险登记册） |
| T3 | %F2K_ROOT%\spec\finance2kg-knowledge-engineering\IMPLEMENTATION.md | 实施规格 |
| T4 | %F2K_ROOT%\spec\finance2kg-knowledge-engineering\CHECKLIST.md | 验收清单（§9 对账表 / §10.1 验收统计） |
| T5 | %F2K_ROOT%\SPEC_PROCESS.md | 本仓流程宪法 |
| T6 | %F2K_ROOT%\CODE_WIKI.md | 派生视图与统计声明（§2.1 树 / §6 门禁声明 / §9 索引 / §10 stats） |
| T7 | %F2K_ROOT%\docs\M7_EVIDENCE_LOG.md | 证据账本（§1 样本表 43 行 / §2 分桶 / §5 hits） |
| T8 | %F2K_ROOT%\docs\PROGRESS.md | 待办（P-001 ~ P-038） |
| T9 | %F2K_ROOT%\docs\COMPLIANCE_TABLE.md | 上游符合性判定表（C-1 ~ C-9 + §6.1 残余边界） |
| T10 | %F2K_ROOT%\docs\ASSERTION_EVIDENCE_FRAMEWORK.md | 断言框架适配层 |
| T11 | %F2K_ROOT%\docs\DECISION_RECORD_CONTRACT.md | 决策记录契约适配层 |
| T12 | %F2K_ROOT%\adr\ADR-0001*.md ~ ADR-0006*.md | 架构决策记录（6 份） |
| T13 | %F2K_ROOT%\adr\README.md | ADR 索引 |
| T14 | %F2K_ROOT%\docs\decisions\DECISION_REGISTRY.md | 决策登记汇总（DEC-001 ~ DEC-029） |
| T15 | %F2K_ROOT%\docs\discoveries\README.md | 发现日志（F2K-DIS-001 ~ 025） |
| T16 | %F2K_ROOT%\docs\NOISY_SOURCE_EXTRACTION.md | 噪音源处理提案（已落地） |
| T17 | %F2K_ROOT%\docs\SOURCE_QUALITY_CROSSVALIDATION.md | 源质量与交叉验证提案（已落地） |
| **T18** | %F2K_ROOT%\docs\IMPLEMENTATION_BATCH_PLAN.md | **本轮新增**：总体任务批次规划（P-038：B0~B6 七批 + 里程碑 M-0~M-6） |
| **T19** | %F2K_ROOT%\docs\PUBLISHING.md | **本轮新增**：发布仓机制说明（ADR-0006 双仓脱敏投影） |
| **T20** | %F2K_ROOT%\scripts\sanitizer.py | **本轮新增**：脱敏投影生成器（MAPPING / EXCLUDE / WHITELIST / SENSITIVE） |
| **T21** | %F2K_ROOT%\adr\ADR-0006-git-initialization-and-sanitized-publishing.md | **本轮新增**：git 化与脱敏发布决策记录 |
| T22 | %F2K_ROOT%\docs\audit\INDEPENDENT_PASS_20261228_TASK.md | **本任务书自身**（审它的形式与登记闭合） |

## 2. 判据来源（只读权威源）

| 判据 | 权威源 | 位置 |
|---|---|---|
| DC1–DC6 契约 | %SPEC_WORKFLOW_ROOT%\spec\doc-contract\PLAN.md | §1（DC1 起 L44 / DC2 L64 / DC2.1 L83 / DC3 L103 / DC4 L114 / DC5 L127 / DC6 L142） |
| 断言分级 A/B/C、双源、T1–T4、E1–E5 | %SPEC_WORKFLOW_ROOT%\docs\ASSERTION_EVIDENCE_FRAMEWORK.md | 全文 |
| 决策记录十字段契约 | %SPEC_WORKFLOW_ROOT%\docs\DECISION_RECORD_CONTRACT.md | §2.2 映射表 |
| 本仓 RULE-1~6 与 DC 落点 | %F2K_ROOT%\SPEC_PROCESS.md | §2 / §6 / §6.1 |
| 门禁数值真值源 | %F2K_ROOT%\spec\finance2kg-knowledge-engineering\DESIGN.md | §9.5 实施路线表 |

> **DC1 适用范围注是硬信息**：七字段强制面仅覆盖 spec/<feature>/ 下的**新** feature 文档；存量 docs/** 不追溯回填。**不要**把「docs 下某文件没有 front-matter」报成违规。
> **上游基线**：docs/audit/UPSTREAM_BASELINE_20261224.sha256（594 行，2026-12-24 重新基线）。**旧基线 INDEPENDENT_PASS_20261223_BASELINE.sha256 自此 mismatch 属预期，不得报成违规**。
> **已知偏离登记面**：T9 已登记 C-1 ~ C-9（九项）。对这些项请**核对登记是否准确**（描述与制品实际一致、登记完整），**不要**当新发现重复登记；若核对不通过，另开发现条目并注明「与 T9 登记不符」。

## 3. 审查项（A1–A14）

### A1 三校验器 + sanitizer 只读复跑

- 动作：在 %F2K_ROOT% 下依次运行（均设 PYTHONDONTWRITEBYTECODE=1）：
  `python scripts\dc_validator.py`、`python scripts\m7_stats.py`（**不加 --write**）、`python scripts\repo_stats.py`、`python scripts\sanitizer.py --check`（只读自检模式，**不加投影生成**）。
- 输出：每个校验器的「文件数 / 结果数 / 违规数 / 退出码」原文数字；非零退出码原样抄录。
- 判据：SPEC_PROCESS §6 RULE-5。

### A2 DC1 front-matter

- 动作：受管面 = 全仓带 front-matter 的 .md 减去 spec/templates/ 六份上游模板。**实际枚举**这个集合（应含 T22 本任务书自身），逐个核对围栏闭合、七字段齐全、前 10 行内。
- 输出：受管面机械计数 + 逐文件三栏判定 + **与 T9 §2 DC1 行声明计数（计 28 个）比对**。

### A3 DC2 / DC2.1 状态词表

- 动作：① 每个受管文档 type/status 对照 DC2 词表；② PROGRESS §1「状态」列只含 pending / in-progress / blocked / done。
- **判别规则**：CHECKLIST 实例档按 id 含 CHECKLIST 段判定。

### A4 DC3 引用档位 / DC4 命名空间

- 动作：① 仓内相对链接可解析；② 跨仓引用带档位前缀（源项目· / 外部· / 本地工具·）——**重点抽查 git 化新增文件**（PUBLISHING.md / ADR-0006 / 本任务书 / 批次规划文档）；③ 全仓 front-matter id 唯一；④ SPEC_PROCESS §5 登记表与实际 id 集合一致。

### A5 DC5 版本引用一致性

- 动作：找全部「**基于实施 / **基于设计 / **基于调研」头部声明行，比对声明版本与目标 front-matter version。**另核对 T6 §9 索引表每一行的版本 token == 目标 front-matter version**（本轮新增：PROGRESS v1.21 / M7 v1.26 / COMPLIANCE_TABLE v1.21 / 批次规划 v1.0 / CODE_WIKI 行 v1.11 等）。

### A6 DC6 实施复用证据

- 动作：检查 IMPLEMENTATION 外部复用证据节形态（N/A 理由非空 或 五节齐全）。注意 DC6 只前向（P≥187）作用域——据上游判据原文判断「不适用」是否成立。

### A7 断言分级与 R7「声明 = 机械重数」

- 动作：
  1) 实数 T1：A 事实类（正文【A】行）、B 推断类、假设区（附录 C [H#] 标记）条数；与 T1 §0 统计表声明（62 / 10 / 2）**逐项**比对。**计数口径必须声明**（附录 B JSON 机读块与正文条目防重复计数）。
  2) 抽查**至少 3 条** A 级断言：带 URL + 可 grep 原文引文；用 grep -F 实际复验其中至少 1 条的引文逐字存在。
  3) **重点（本轮新增面）**：附录 C 假设区当前应只有 H3（不可判定）与 H7（待查证）两条——核对状态词表使用是否属于三态（待查证 / 不可判定 / 已证伪）；正文有无把 H3 / H7 当作结论性论据引用。

### A8 决策记录十字段

- 动作：① 6 份 ADR 是否都有「决策记录（record_decision 字段映射）」节 + 十字段；② T14 登记与 ADR 一一对应（登记号 ↔ 文件 ↔ 十字段）；③ **DEC-028 / DEC-029 是否已登记**（DEC-028 总纲索引式写法 / DEC-029 git 化发布纪律）。

### A9 M7 账本对账

- 动作：核对 T7：
  1) §1 样本表（应 43 行）每行 7 列；「发现」列形如 N（xP1+yP2+zP3：…）且各级计数之和 = N；
  2) §2 分桶表「合计」行 = 各行之和（106）；
  3) §5 hits：samples 43 = §1 行数；form2_total 106 = pre_ledger + from_samples；findings p1+p2+p3 之和 = §1 发现列 N 之和；
  4) **样本 43 行**（P-038 批次规划轮）「发现」列与「形态 II 复发」列是否为 0 且口径注含「样本 43 的 0」。

### A10 派生视图与真值源对账

- 动作：核对 T6：
  1) §2.1 树 vs 实际结构（树前有省略规则，据其判断有意省略 vs 漏登；**重点**：IMPLEMENTATION_BATCH_PLAN.md、PUBLISHING.md、sanitizer.py、ADR-0006、本任务书是否入树）；
  2) §6 门禁声明每个计数实际枚举（spec feature 1 / ADR 7 / dev-log 4 / scripts 4 / templates 6 / hooks 3 / 待办 38 / M7 样本 43 / 形态 II 106 / 视图层 27 / 占比 25%）；
  3) §9 索引版本行全对；§10 declared 与 facade_baseline 实际一致；
  4) docs/evidence.svg 三个数字节点 == hits（samples 43 / form2_total 106 / 视图层 27）+ as_of 时点。

### A11 批次规划文档专项（**本轮重点**）

- 动作：核对 **T18**（docs/IMPLEMENTATION_BATCH_PLAN.md）：
  1) front-matter 七字段 + DC1 前置位置；
  2) **§1 批次总览表 vs T2 §9.5 实施路线表逐项对账**——每批「退出门禁」的数值阈值（≥ 0.90 / 0.95 / 0.85 / 0.98 / 0.5% / 30min / 3s 等）是否与 DESIGN §9.5 对应行**逐字一致**；工期量级是否引用 v1.2 修正表；「未达标延期不降阈值」纪律是否承接；
  3) §3 依赖图 vs §1 表「前置」列一致性（B4 双前置 B2 + B3；B3 前置 = B1；主链序）；
  4) §4 里程碑 M-0 ~ M-6 与批次门禁对应；H7 闭合点声明（M-2）是否与 RESEARCH 附录 C H7 条目、PROGRESS P-014 行表述一致；
  5) §5 治理衔接表：P-014 blocked 表述 vs PROGRESS P-014 行 / CHECKLIST 2.12；「设计层产物不触碰 ADR-0003 边界」声明 vs ADR-0003 原文边界；
  6) 登记闭合三处：PROGRESS P-038 行（done）、T6 §9 索引行（v1.0）、T9 §2 DC1 行受管面计数（计 28 个——含本任务书）；
  7) **反向检查**：批次表有无**新增** DESIGN §9.5 之外的门禁数值（若有，是否标注真值源出处；若数值与 §9.5 漂移即属「双源失配」）。

### A12 git 化与脱敏发布专项（**本轮重点**）

- 动作：核对 git 化新增面：
  1) T21（ADR-0006）十字段映射齐备 + 决策内容（双仓架构 / 字节精确 / 单一快照不伪造历史）；
  2) T19（PUBLISHING.md）占位符表 vs T20（sanitizer.py）MAPPING 常量**逐条对账**（应 9 条映射）；排除清单 5 件 vs EXCLUDE 常量；白名单 4 条 vs WHITELIST 常量；
  3) T19 / T21 正文的敏感路径模式是否用**抽象描述**而非正则字面量（门禁自指防复发——若正文写有三类盘符路径模式的字面量（模式定义见 sanitizer 源码 SENSITIVE 正则）且未被白名单覆盖，报自指违规）；
  4) T9 判定表 C-3 行「已裁决并执行」与 C-9 行双仓口径登记是否与制品实际一致；
  5) `git log --oneline`（只读）快照链形态：是否与 PROGRESS P-023 前置注记「每治理轮收尾追加真值仓 commit → 投影 → 发布仓 push」一致；commit 消息是否与 PROGRESS / M7 样本行对应；
  6) .gitattributes（`* -text` 字节精确）与 .gitignore 覆盖面 vs CODE_WIKI 树注记。

### A13 诚实边界执行

- 动作：
  1) RESEARCH 未直取项（GICS / ISO 3166 / ISO 639 / Semantic Scholar API / BQL / NIST AI 600-1 / PROSPERO 等）是否在任何位置被当作**判据支撑**使用（而不仅是「未直取登记」）；
  2) P-014 blocked 的表述三处一致（PROGRESS P-014 行 / CHECKLIST 2.12 / T18 §5）——有无任何一处写成「已启动 / 已解锁」；
  3) 假设区 H3「不可判定」是否被正文当结论引用；H7 是否有「阈值已校准」的越界表述（校准应挂 M-2 实施期）；
  4) 批次规划「工期量级为估算、不构成时间承诺」声明存在性。

### A14 跨节计数对账专项

- 动作：以下读数面**逐项实际重数并交叉比对**（历史欠账重灾区，R2 轮曾检出多处）：
  1) CHECKLIST §9 对账表全部行（A 62 / B 10 / 假设区 2 / 总数 56 / 通过 52 / 待办 4）声明值 vs 机械读数；
  2) T9 §3「统计声明」行（RESEARCH §0 声明 62 / 10 / 2；CHECKLIST §10.1 声明 56 / 52 / 0 / 4）vs 实际；
  3) RESEARCH §4.1 诚实边界句「57 条外部 A 级（T1 56 + T2 1）」vs §2.5 实际外部行数；
  4) CHECKLIST §1.2「（A 62 / B 10 / H 5）」注记；
  5) T6 §6 视图层占比 25% == int(27 / 106) 重算。

## 4. 输出格式（严格按此结构输出，不要增删顶层标题）

## 审查结果

### 4.1 审查元信息

- 审查会话：opencode CLI 独立会话（异基座）
- 审查项覆盖：A1–A14 逐项是否完成
- 实际读过的判据源文件清单（绝对路径）
- 实际执行过的命令清单（逐条，含退出码）

### 4.2 逐项结论表

| 审查项 | 结论 | 一句话理由 |
|---|---|---|

结论只允许四值：**符合 / 违规 / 不适用 / 无法判定**。

### 4.3 发现清单

每条按此格式（编号连续，F-01 起）：

### F-01 | P1 | <载体绝对路径>

- 定位：<行号或章节号>
- 判据：<权威源绝对路径 + 行号 / 条款号>
- 问题：<一句话>
- 原文引文：> <逐字抄录的原文>
- 建议：<一句话>

级别只允许 P1 / P2 / P3：**P1** = 违反明确判据且阻断；**P2** = 偏离判据或「声明与实际不符」；**P3** = 非违规改进建议。
若某条发现横跨多个载体，拆成多条。

### 4.4 无法判定项

| 编号 | 事项 | 无法判定的原因 |
|---|---|---|

### 4.5 观察（非违规）

- <建议>（载体：<绝对路径>）

### 4.6 总体结论

一段话：被评制品集是否满足上游 DC1–DC6 与本仓 RULE-1~6 判据；若不满足，列出 P1 / P2 数量与主要问题簇。

## 5. 处置规则（作者侧预告，审查者无须执行）

发现将由作者侧逐条裁决：确认属实的入 M7 样本 44 登记；误报驳回并留痕；跨轮复发对照 R-A ~ R-E 复发规律锚点归类。
