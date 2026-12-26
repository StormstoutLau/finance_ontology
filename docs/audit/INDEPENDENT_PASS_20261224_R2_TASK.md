---
id: F2K-AUDIT-TASK-20261224-R2
type: design
version: 1.0
status: verified
date: 2026-12-24
depends: [F2K-SPEC-PROCESS, F2K-M7]
upstream: null
---

# 独立审查任务书 · 异基座独立 pass · 第二轮（2026-12-24）

> **任务书性质**：本文件是交给**独立审查会话**的唯一指令载体。审查者**不是**被评制品的作者。
> **执行方**：opencode CLI 独立会话。**本轮为双基座交叉**：两个独立会话各自独立执行本任务书，彼此**不可通信**、不可看到对方的产出，也不可看到 2026-12-23 第一轮的发现清单（docs/audit/INDEPENDENT_PASS_20261223_RAW.txt 与 ..._REPORT.md）——以免被既有结论锚定。
> **审查模式**：**只读**——禁止写入、修改、删除任何文件；禁止修复问题；禁止「顺手帮忙」。
> **产出**：结构化发现清单，写入审查会话的**最终回答**（**不落盘到本仓**；由作者侧逐条裁决后登记进 [M7 证据账本](../M7_EVIDENCE_LOG.md)）。
> **编号已迁移（2026-12-24）**：本文件正文中的 `DIS-NNN` 为**迁移前**编号（本仓发现编号已全序列迁至 `F2K-DIS-NNN`）。**历史正文不改写**；跨仓检索请按 [发现日志](../discoveries/README.md) 的「编号别名对照表」判读。
> **本轮背景**：第一轮（2026-12-23，单基座 opencode/deepseek-v4.1-flash-free）发现 17 条（2P1+15P2）+ 5 条 P3，已全部处置；此后本仓新增了源质量分层提案（docs/SOURCE_QUALITY_CROSSVALIDATION.md）、低密度高噪音源处理提案（docs/NOISY_SOURCE_EXTRACTION.md）与相应登记面（DIS-017~019 / P-026~027 / F2K-DEC-019~020 / M7 样本 16~17）。**本轮重点是这些新增面与其登记闭合**。

## 0. 硬约束（违反即本轮无效）

1. **只读**：不得创建、修改、删除任何文件；不得执行任何写盘命令（含输出重定向、Set-Content、New-Item、Out-File、Copy-Item、写脚本落盘、m7_stats.py --write 等）。**唯一的例外是 Python 解释器写 __pycache__**——为避免它，请设环境变量 PYTHONDONTWRITEBYTECODE=1。
2. **零写入上游**：%SPEC_WORKFLOW_ROOT% 与 %SPEC_RUNNER_ROOT% 是只读上游，禁止写入。
3. **每条发现必须有原文引文**：文件绝对路径 + 行号 + 可 grep 的逐字原文。**没有原文引文的一般性评论不要写进发现清单**。
4. **不得修复**：发现即报告，处置由作者侧裁决。
5. **不得跳过审查项**：A1–A12 每一项都必须给出结论。
6. **不判定面要老实标**：因规则不适用（如 DC6 只前向作用域、DC5 不判定面、DC1 的 P-173 适用范围注）而不能判定的，必须标「不适用」并引用判据原文行号，**不得报成「通过」，也不得报成「违规」**。
7. **风格偏好单独放**：不违反判据的改进建议放 §4.5「观察」，级别固定 P3。
8. **本轮独立于第一轮**：**不得**引用、复述或以「第一轮已发现」为由回避某个问题；按本轮制品状态独立判定。

## 1. 被评制品（绝对路径）

| 编号 | 文件 | 说明 |
|---|---|---|
| T1 | %F2K_ROOT%\spec\finance2kg-knowledge-engineering\RESEARCH.md | 调研与断言分级（A / B / 假设区） |
| T2 | %F2K_ROOT%\spec\finance2kg-knowledge-engineering\DESIGN.md | 总体设计（体积最大；重点看 front-matter、头部「基于…」行、章节序） |
| T3 | %F2K_ROOT%\spec\finance2kg-knowledge-engineering\IMPLEMENTATION.md | 实施规格（外部复用证据在 §11） |
| T4 | %F2K_ROOT%\spec\finance2kg-knowledge-engineering\CHECKLIST.md | 验收清单（§10.1 验收统计） |
| T5 | %F2K_ROOT%\SPEC_PROCESS.md | 本仓流程宪法（DC 落点 + RULE-1~6 的 rules 机读块 + §5 命名空间登记） |
| T6 | %F2K_ROOT%\CODE_WIKI.md | 派生视图与统计声明（§1 导航 / §2.1 树 / §6 门禁声明 / §9 索引 / §10 stats 块） |
| T7 | %F2K_ROOT%\docs\M7_EVIDENCE_LOG.md | 证据账本（§1 样本表 / §2 分桶表 / §3 复发规律 / §4 未覆盖项 / §5 hits 机读块） |
| T8 | %F2K_ROOT%\docs\PROGRESS.md | 待办（§1 任务表，DC2.1 任务态；§2 三域视图；§3 执行顺序；§4 诚实边界） |
| T9 | %F2K_ROOT%\docs\COMPLIANCE_TABLE.md | 上游符合性判定表（C-1~C-5 偏离登记 + §6.1 残余边界登记） |
| T10 | %F2K_ROOT%\docs\ASSERTION_EVIDENCE_FRAMEWORK.md | 断言框架适配层 |
| T11 | %F2K_ROOT%\docs\DECISION_RECORD_CONTRACT.md | 决策记录契约适配层 |
| T12 | %F2K_ROOT%\adr\ADR-0001*.md ~ ADR-0005*.md | 架构决策记录（每份含「决策记录（record_decision 字段映射）」节） |
| T13 | %F2K_ROOT%\adr\README.md | ADR 索引 |
| T14 | %F2K_ROOT%\docs\decisions\DECISION_REGISTRY.md | 决策登记汇总 |
| T15 | %F2K_ROOT%\docs\discoveries\README.md | 发现日志（DIS-001~019） |
| **T16** | %F2K_ROOT%\docs\NOISY_SOURCE_EXTRACTION.md | **本轮新增**：低密度高噪音源的有效信息提取（清洗 / 压缩 / 增量 / 真伪判别）分析与提案 |
| **T17** | %F2K_ROOT%\docs\SOURCE_QUALITY_CROSSVALIDATION.md | **本轮新增**：源质量分层（Q 轴）与主张级交叉验证（X 轴）分析与提案 |
| **T18** | %F2K_ROOT%\docs\audit\INDEPENDENT_PASS_20261224_R2_TASK.md | **本任务书自身**（审它的形式与登记闭合） |

## 2. 判据来源（只读权威源）

| 判据 | 权威源 | 位置 |
|---|---|---|
| DC1 统一 front-matter（七字段 + 前 10 行位置约定 + P-173 适用范围注） | %SPEC_WORKFLOW_ROOT%\spec\doc-contract\PLAN.md | §1 DC1（起 L44） |
| DC2 状态词表（type 主轴；design 一般档 / CHECKLIST 实例档） | 同上 | §1 DC2（起 L64） |
| DC2.1 任务态四取值 + 来源列 | 同上 | §1 DC2.1（起 L83） |
| DC3 引用四档 + P-173 本地留存注 | 同上 | §1 DC3（起 L103） |
| DC4 命名空间登记 | 同上 | §1 DC4（起 L114） |
| DC5 版本引用一致性（六条判据 + 不判定面） | 同上 | §1 DC5（起 L127） |
| DC6 实施复用证据结构（九条判据 + 只前向作用域） | 同上 | §1 DC6（起 L142） |
| 断言分级 A/B/C、双源规则、T1–T4、E1–E5 | %SPEC_WORKFLOW_ROOT%\docs\ASSERTION_EVIDENCE_FRAMEWORK.md | 全文 |
| 决策记录十字段契约 | %SPEC_WORKFLOW_ROOT%\docs\DECISION_RECORD_CONTRACT.md | §2.2 映射表 |
| 本仓 RULE-1~6 与 DC 落点 | %F2K_ROOT%\SPEC_PROCESS.md | §2 / §6 / §6.1 |

> 你可以读取上述任何文件（跨目录读取已验证可用）。
> **DC1 的「适用范围注」是硬信息**：DC1 七字段的强制面仅覆盖 spec/<feature>/ 下的**新** feature 文档；存量 docs/** 不追溯回填，dc_validator M2 对无 front-matter 文件保持 skip。**不要**把「docs 下某文件没有 front-matter」报成违规。
> **上游已受理本仓裁决包**（上游 ADR-0012 v1.1 accepted，受理批 P-190；上游 ADR-0006 v1.13 附录 A 入表 RF-002）。本仓判定表 §0 已按此更新为「上游变更登记」并另出新基线 docs/audit/UPSTREAM_BASELINE_20261224.sha256（594 行）。**旧基线 INDEPENDENT_PASS_20261223_BASELINE.sha256 自此 mismatch = 11，属预期，不得报成违规**——它是历史留痕。

## 3. 审查项（A1–A12）

### A1 三校验器独立复跑（对应 RULE-5）

- 动作：在 %F2K_ROOT% 下依次运行：
  python scripts\dc_validator.py、python scripts\m7_stats.py、python scripts\repo_stats.py
  **只读模式**：m7_stats.py **不要加 --write**；repo_stats.py 无写通道；dc_validator.py 可加 --check-all。
- 输出：每个校验器的「受管文件数 / 结果数 / 违规数 / 退出码」原文数字；任何非零退出码须原样抄录报错文本与所在文件行号。
- 判据：[SPEC_PROCESS](../../SPEC_PROCESS.md) §6 RULE-5「制品定稿后由独立 pass 复跑三校验器并逐项对账」。
- **注意**：请设 PYTHONDONTWRITEBYTECODE=1，避免生成 __pycache__（那也算写盘）。

### A2 DC1 front-matter

- 动作：逐个读 T1–T5、T10–T12、T14、T15、**T16、T17、T18** 的**前 12 行**；核对 front-matter 围栏是否存在且**闭合**（既有开围栏也有紧跟字段后的闭围栏），七字段（id / type / version / status / date / depends / upstream）是否齐全，是否位于**前 10 行内**。
- 输出：逐文件给出「围栏闭合 / 七字段齐全 / 字段取值」三栏判定。
- **注意**：T16 / T17 / T18 是本仓自有载体，其 upstream 应为 null；若被写成指向某上游路径，请核对是否与 DC4 与 §5 语义一致。

### A3 DC2 / DC2.1 状态词表

- 动作：
  1) 取每个受管文档的 type 与 status，对照 DC2 表判定其所属词表，检查 status 是否在对应词表内。
  2) 检查 [PROGRESS](../PROGRESS.md) §1 任务表「状态」列取值是否只含 pending / in-progress / blocked / done 四值。
- **判别规则**：CHECKLIST 实例档按 **id 含 CHECKLIST 段**（以 - 分隔）判定——**不是**文件名，**不是**后缀子串。

### A4 DC3 引用标注 / DC4 命名空间

- 动作：
  1) 检查正文相对链接是否可解析（DC3 档 1）；
  2) 检查跨仓引用是否带档位前缀（源项目· / 外部· / 本地工具·）；
  3) 检查全仓 front-matter id 是否唯一（DC4）。
- **重点**：核对 [SPEC_PROCESS](../../SPEC_PROCESS.md) §5 命名空间登记表与全仓实际 id 集合是否一致——特别检查上游 id（ADR-0006 / ADR-0007 / DIS-007 / RULE-1~6 / FWK-ASSERTION / FWK-DECISION-RECORD）是否被本仓文档**复用**从而撞号；并检查 §5 表内「外部·上游」行声明的 id 是否确实属于上游而非本仓。**另核对 T16 / T17 的稳定 id（F2K-NOISY-SOURCE-EXTRACTION / F2K-SOURCE-QUALITY）是否已入 §5 登记表**——未入册且被跨文档复用时属漏登。

### A5 DC5 版本引用一致性

- 动作：找出全部行首为「**基于实施」「**基于设计」「**基于调研」「**设计来源」「**设计依据」「**被验收物**」:」的头部声明行；对每一行的链接目标读其 front-matter version；比对声明行写的版本号与目标实际版本。
- 输出：逐条给出「声明版本 / 目标文件实际版本 / 是否一致 / 定位行号」。
- **注意不判定面**：无版本写法 / 目标无 front-matter / 目标不存在 / 代码围栏内 / 行内代码跨度内——这些不判定，不得报违规。

### A6 DC6 实施复用证据结构

- 动作：检查 T3 的 §11 是否为二形态之一：① 「外部复用: N/A（理由：…）」且理由非空；或 ② 五节齐全。
- **注意作用域**：DC6 只前向（P≥187）且本仓 feature 编号与上游独立 → **很可能整体不适用**。请据上游判据原文判断「不适用」是否成立，并引用判据原文行号给出结论，**不要**报成违规。

### A7 断言分级与「声明 = 机械重数」（R7）

- 动作：
  1) 数 T1 中 A 事实类条数（正文形如【A】）、B 推断类条数（正文形如 "id": "B#"）、假设区条数（形如 [H#]）；与 T1 §0 统计表声明的三个数字**逐项**比对。
  2) 抽查**至少 3 条** A 事实类断言：是否带 URL + 可 grep 原文引文；说明抽样条数与抽样结果。
  3) 核对 T10 适配层相对上游断言框架是否有**漏项**——至少检查：双源规则（[单源-待二核] 标注）、T4 转述必须回溯到 T1/T2、A 事实类必须有原文引文、E5 推测禁止入正文结论。
- **计数口径必须声明**：T1 附录 B 是 JSON 机读块、附录 C 是假设区；请说明你的计数口径，避免把机读块条目与正文条目重复计数或漏计。

### A8 决策记录十字段

- 动作：
  1) 对 T12 的 5 份 ADR，核对是否都有「## 决策记录（record_decision 字段映射）」节，且含十字段：category / scenario / reasoning / outcome / confidence / entities / decision_maker / metadata / valid_from / valid_until。
  2) 核对 T14 登记汇总与 5 份 ADR 是否一一对应（登记号 ↔ ADR 文件 ↔ 十字段）。
- 判据：上游 DECISION_RECORD_CONTRACT.md §2.2 映射表。

### A9 M7 账本对账

- 动作：核对 [M7 证据账本](../M7_EVIDENCE_LOG.md)：
  1) §1 样本表每行「发现」列是否形如 N（xP1+yP2+zP3：说明），且各级计数之和 = N；「形态II复发」列是否以数字开头。
  2) §2 分桶表「合计」行是否等于各行之和。
  3) §5 hits 块 form2_total 是否 = form2_pre_ledger + form2_from_samples；samples 是否 = §1 表数据行数。
  4) hits 块 findings 的 p1 / p2 / p3 之和是否 = §1 表所有「发现」列 N 之和。
- **重点（本轮新增面）**：M7 §1 样本 16 与样本 17 两行的「发现」列前导整数与 xP1+yP2+zP3 之和是否自洽；§2 分桶表是否含「M7 证据账本」载体行且与样本 17 的形态 II 复发数对应；§3 复发规律 R-E 是否已收录样本 17 的新实例。

### A10 派生视图与真值源对账

- 动作：核对 [CODE_WIKI](../../CODE_WIKI.md)：
  1) §2.1 目录树列出的目录 / 文件是否与 %F2K_ROOT% 实际结构一致（有漏列或多列都要报）；**注意树前有「省略规则」声明**，请据该声明判断哪些差异属「有意省略」而非漏登；
  2) §6 门禁声明中**每一个**计数（spec feature 目录 / ADR 文件 / 开发日志 / 校验脚本 / 模板 / 门禁 hook / 待办条目 / M7 样本 / 形态 II 合计 / 视图层合计 / 占比）是否与文件系统实际枚举一致——**请实际枚举，不要照抄 §6**；
  3) §9 索引行的版本号是否等于目标文件 front-matter version；**T16 / T17 是否已入索引**；
  4) §10 stats 块 declared 与 facade_baseline 是否与实际一致；
  5) **docs/evidence.svg 的三个数字文本节点是否等于 M7 §5 hits 的 samples / form2_total 与分桶表的视图层合计**。

### A11 本轮新增制品与登记面闭合（**本轮重点**）

- 动作：核对 **T16**（docs/NOISY_SOURCE_EXTRACTION.md）及其全链登记是否闭合：
  1) CODE_WIKI **§1 导航 / §2.1 树 / §9 索引**三处是否都登记了 T16（及 T17）；§9 行的版本 token 是否 == 目标 front-matter version；
  2) CODE_WIKI §10 declared.progress_tasks 是否 == PROGRESS §1 中 P 任务行（行首形如竖线 P-三位数字 竖线）的行数；facade_baseline 三值是否 == M7 §5 hits 的对应值；
  3) CODE_WIKI §6 门禁声明的**每个**计数是否 == 机械重数（实际枚举）；
  4) docs/evidence.svg 三个文本节点是否 == hits；
  5) 发现日志 **DIS-019** 是否为 open、是否带 **P-027** 对应待办、编号是否连续；
  6) PROGRESS 是否含 **P-027** 行、状态是否属于 pending / in-progress / blocked / done、§2 三域视图与 §3 执行顺序是否都提及 P-027；
  7) 决策登记是否含 **F2K-DEC-020** 且十字段齐备（category / scenario / reasoning / outcome / confidence / entities / decision_maker / metadata / valid_from / valid_until 的**映射位置**在正文可定位）；
  8) M7 §1 是否含**样本 17** 行；§2 分桶表「合计」是否 == 各行之和；§5 hits 是否自洽；
  9) **判定表 §6.1 的残余边界登记行数，是否与 M7 §4「残余诚实边界 N 条」的声明数同源一致**（逐条对应：DIS-013 ~ DIS-019）；
  10) 判定表 §3 的 A 类判据行是否已引**材料处理轴**指针（否则属「判据面窄于实际」）。
- 输出：逐项结论；任何漏登 / 多登 / 声明与实际失配都要报，并给逐字原文引文。

### A12 诚实边界执行（本轮新增专项）

- 动作：核对 **T16**：
  1) 是否存在把「提案」表述成「已落地」的句子（重点看 §0 / §5 / §8 / §10）；
  2) 正文（§2 / §3）引用的外部来源，是否都能在 §3.1「已直取原文」表里找到对应条目（编号 N-1 ~ N-10）；**§3.3 未直取清单**中的条目是否被正文当作**判据支撑**使用——重点查 FINRA Rule 2210 / SEC Regulation AC / CFA·NIRI / ECTSUM 论文正文 / ACM WSB / ESWA 2021；
  3) §4 对本地对照仓 %FIN_AGENT_ROOT% 的表述是否都标为「转述级」并声明「不作判据支撑」；有没有把该仓的数字写成本仓的实测读数；
  4) 发现日志 DIS-019、判定表 §6.1、PROGRESS §4 三处对「本仓当前不执行」的表述是否一致，有无任何一处写成已落地 / 已关闭；
  5) §10 诚实边界是否覆盖「未直取」「转述级」「提案未落地」「无代码实现」四项。
- **特别检查反向风险**：本仓是否在**任何位置**把外部主张当作本仓 A 级断言的支撑（而不仅是当设计提案的来源）。

## 4. 输出格式（严格按此结构输出，不要增删顶层标题）

## 审查结果

### 4.1 审查元信息

- 审查会话：opencode CLI 独立会话（异基座）
- 审查项覆盖：A1–A12 逐项是否完成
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

一段话：被评制品集是否满足上游 DC1–DC6 与本仓 RULE-1~6 的判据；若不满足，列出 P1 / P2 数量与主要问题簇。

## 5. 已知偏离登记的处理规则

T9 已登记 **C-1 ~ C-5** 五项已知偏离。对这些项，请**核对 T9 的登记是否准确**（描述是否与制品实际一致、是否登记完整），**不要**把它们当作新发现重复登记；若核对不通过，另开发现条目并注明「与 T9 登记不符」。

T9 §6.1 另登记了 **7 条残余边界**（DIS-013 ~ DIS-019，均 open、各挂待办）；**这是登记面，不是违规**。但请按 A11 第 9 项核对「残余边界登记行数 ↔ M7 §4 声明数」是否同源一致。

## 6. 双基座说明

本任务书由**两个独立 opencode 会话**分别执行。**你看不到对方的产出，也不需要对齐对方**。请独立完成 A1–A12 并按 §4 格式输出。作者侧将做**交叉比对**：两轮共同命中的发现优先处置；仅一轮命中的发现逐条复核后再决定是否登记。
