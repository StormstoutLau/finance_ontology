---
id: F2K-AUDIT-P018-PACKAGE
type: design
version: 1.2
status: verified
date: 2026-12-24
depends: [F2K-SPEC-PROCESS, F2K-M7, F2K-COMPLIANCE-TABLE]
upstream: null
---

# P-018 上游裁决包 · C-5「A-E1 本机可复算变体」是否被上游接受

> **性质**：本仓向**上游**（`%SPEC_WORKFLOW_ROOT%`）提出的**裁决请求包**。受理路径 = 上游 ADR-0006 **决策 4 回流通道** → ADR-0009 **Discovery/ADR 网关**（人工纪律，无自动同步）。
> **状态**：**已提交并被上游受理**（上游 [源项目·ADR-0012](%SPEC_WORKFLOW_ROOT%/adr/ADR-0012-assertion-a-e1-local-replayable-variant.md) v1.1 `accepted`，受理批 P-190，2026-12-24；[源项目·ADR-0006](%SPEC_WORKFLOW_ROOT%/adr/ADR-0006-assertion-framework-dual-copy-authority.md) 附录 A 入表 **RF-002**，计入 = 是，窗口 W2）。受理结果 = **Q1 是 / Q2 成立子形态、以三要素为界 / Q3 是**；R1（CONSUMERS 登记）**受理但本批不实施**（转上游 Layer-1 待办）。预审记录见 [预审报告](./P018_UPSTREAM_ADJUDICATION_PREREVIEW.md)（含 2026-12-24 复跑轮与受理结果 §7）。
> **零写入（递交前）**：递交前对 `%SPEC_WORKFLOW_ROOT%` 与 `%SPEC_RUNNER_ROOT%` **零写入**（592 文件 SHA-256 与 [哈希基线](./INDEPENDENT_PASS_20261223_BASELINE.sha256) 逐行比对，mismatch = 0）。**递交后上游因受理本包发生受控变更**（11 文件改 + 2 新增）⇒ 旧基线自此 mismatch = 11，新基线见 [UPSTREAM_BASELINE_20261224.sha256](./UPSTREAM_BASELINE_20261224.sha256)；该变更由**人工在上游仓执行**，非本仓写入。

## 0. 摘要（30 秒读懂）

本仓 21 条 A 类事实断言中有 **5 条**（A-17~A-21）以「可原样重放的命令 + 本机读数」承载，**不带 URL 与原文引文**，且读数指向**本机私有路径**。本仓已把它登记为偏离 **C-5**（不改判据、不改等级标签），该条**已于 2026-12-24 由上游裁定**（ADR-0012 v1.1 `accepted`，受理批 P-190）：变体成立、**以三要素为界**、层 C 确认；本仓按三要素收敛的落地见 [RESEARCH](../../spec/finance2kg-knowledge-engineering/RESEARCH.md) §2.4 与 [判定表](../COMPLIANCE_TABLE.md) C-5。

## 1. 裁决请求（3 问 + 1 登记请求）

| 编号 | 请求 | 本仓倾向（工程建议，**非上游结论**） |
|---|---|---|
| **Q1** | **层 A**：A 类断言可否采用「可原样重放的命令 + 读数」作为**外部证据形式之外**的本机变体？ | 请求定义「A-E1 本机可复算变体」，**不降级、不改判据** |
| **Q2** | **层 B**：上游 E1 的「可重放性 = 第三方可原样重放」对**本机私有路径**证据如何适用？是否成立「本机自证变体」，或应要求补**环境锚**（工具版本 / 依赖锁 / 数据快照日期）与**内容锚**（commit / 内容哈希 / 版本化归档 DOI）？ | 建议成立子形态，但把**三要素**（复算协议 + 固定环境 + 内容锚）写进变体定义 |
| **Q3** | **层 C**：上游机读 schema `sources[].path` / `sources[].url` / `sources[].quote` 允许 null 的位，是否即框架内的 **B 类依赖源位**？ | 本仓自认**是**（非本仓缺陷），请上游确认口径 |
| **R1** | **登记请求**：把 `finance2kg` 登记进上游 `scripts/downstream_compliance.py` 的 `CONSUMERS` | 建议登记；本仓非 git 仓，J-1 / J-2 / J-4 需**人工口径变体**——本仓侧**等价读数面已预置**（见 §5.1），上游登记后即可与本仓读数逐项对照 |

## 2. 三层偏离的精确结构

| 层 | 内容 | 上游判据出处（只读） |
|---|---|---|
| **层 A** | A 类断言的**证据形式**：本仓 5 条为「命令 + 读数」，无 URL / 原文引文 | 上游 FWK-ASSERTION §1：A 类证据形式 = **URL + 原文引文**（≤3 行、可 grep） |
| **层 B** | **取证等级口径**：本仓适配层曾把「本机私有路径读数」标为 E1，而上游 E1 的可重放性 = 第三方可原样重放 | 上游 `SPEC_PROCESS.md` **L413**：`| E1 | 可重放命令（git diff / pytest / --collect-only 输出） | 第三方可原样重放 | 无 |` |
| **层 C** | **轴向错置**：上游机读 schema 的 `sources[].url` / `sources[].quote` 可 null，属框架内 **B 类依赖源位**，非本仓缺陷 | 上游 FWK-ASSERTION 附录 B `assertions` 机读块 |

## 3. 事实与证据（可复核）

### 3.1 本仓侧（A-17~A-21 五条）

形态：PowerShell `Test-Path` / `Get-ChildItem` / `Get-Item` 的可重放读数，零外部依赖。
断言统计：RESEARCH §0 声明 **A = 21 = 外部一手权威 15 + 外部二手权威 1 + 本机可复算（A-E1 变体）5**，与机械重数逐项一致（`dc_validator` M4，零违规）。

### 3.2 上游自身实践同形（E1 可复算）

上游 32 份 `RESEARCH.md` 共 **616** 条 A 类行，仅 **82** 条含 URL（**13.3%**），其余 **534** 条不含。复算命令（只读）：

```powershell
$files = Get-ChildItem '%SPEC_WORKFLOW_ROOT%\spec' -Recurse -File -Filter RESEARCH.md
$hit=0; $miss=0
foreach ($f in $files) { foreach ($l in (Get-Content -LiteralPath $f.FullName -Encoding UTF8)) {
  if ($l -match '(?:^|\|\s*)【A】') { if ($l -match 'http') { $hit++ } else { $miss++ } } } }
```

⇒ 本仓的证据形态与**上游自身实践同形**；真正的分歧不在「是否允许无 URL 的 A 类行」，而在「**是否允许把它标为 E1**」。

### 3.3 外部锚点（判据释义，原文级取证）

| 来源 | 锚点（≤3 行可 grep） | 取证状态 |
|---|---|---|
| reproducible-builds.org | "A build is **reproducible** if given the same source code, **build environment** and **build instructions**, **any party** can recreate bit-by-bit identical copies of all specified artifacts."（https://reproducible-builds.org/docs/definition） | 已直取 |
| SLSA · provenance | "In SLSA 'provenance' refers to **verifiable information** that can be used to track where it came from."（https://slsa.dev/spec/v1.2/provenance） | 已直取 |
| SLSA · build provenance | "a build that takes a git repository URI as a parameter might record the **specific git commit** that the URI resolved to as a dependency"（https://slsa.dev/spec/v1.2/build-provenance） | 已直取 |
| Sandve et al. 2013 | "Replication is the cornerstone of a cumulative science"；"provide a sufficiently clear protocol to allow successful repetition and extension of analyses based on original data"（https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1003285，DOI 10.1371/journal.pcbi.1003285） | 已直取 |
| Software Heritage · SWHID | "**Intrinsic, verifiable, and immutable** identifiers"；"Long-term traceability of code, **even if moved or renamed**"（https://www.softwareheritage.org/software-hash-identifier-swhid/，ISO/IEC 18670） | 已直取 |
| GO FAIR | F1 "(meta)data are associated with detailed **provenance**"；F3 "(meta)data are assigned a **globally unique and persistent identifier**"（https://www.go-fair.org/fair-principles/） | 已直取 |
| Zenodo | "DOI versioning allows you to: edit/update the record's files after they have been published; **cite a specific version** of a record; cite all of versions of a record."（https://zenodo.org/help/versioning） | 已直取（复读遇 403 限流） |
| Chen & Zimmermann 2022 | 金融域先例：数据独立成站 + 版本化 release + 依赖钉死（`requirements.txt`）+ 固定入口命令（https://raw.githubusercontent.com/OpenSourceAP/CrossSection/master/README.md，DOI 10.1561/104.00000112） | 已直取 |
| NASEM 2019 | "computational reproducibility in scientific research is generally expected when the original data and code are available…"（DOI 10.17226/25303） | **原页 403 未直取**——仅摘要级线索，**不作判据支撑** |
| ACM Artifact Review and Badging | "An experimental result is not fully established unless it can be independently reproduced" | **反爬拦截未直取**——仅摘要级线索，**不作判据支撑** |

⇒ 学界、社区工程与金融域先例三方一致的解法，**不是降低断言等级**，而是**把环境钉住使其第三方可验证**（复算协议 + 固定环境 + 内容持久锚）。

### 3.4 本仓已采取的处置（写实、不改判据、不改标签）

- 适配层 E1 行改写为「本机可复算、第三方不可原样重放」，并补引上游 E 级可重放性口径。
- 判定表 C-5 按**层 A / 层 B / 层 C** 重写，判据列补 E1 可重放性，读数列附外部锚点与上游实践读数。
- M7 样本 10 登记 5 条发现（4P2 + 1P3）与 3 处形态 II 复发；派生视图（CODE_WIKI / CHECKLIST / 判定表 / evidence.svg）同步。

## 4. 若上游裁决：本仓三分支与影响面

| 上游裁决 | 本仓后续动作 | 级联规模 |
|---|---|---|
| **接受**（Q1 是、Q2 成立变体） | C-5 关闭；适配层「A-E1 变体」升格为**上游认可的 A 类子形态**；5 条断言不改标签 | 小（口径登记 + 派生视图） |
| **部分接受**（Q1 是、Q2 要求补锚） | 5 条断言**保留 A 标签**但须补环境锚与内容锚（commit / 内容哈希 / 版本化归档 DOI） | 中（5 条断言行改写 + RESEARCH §0 声明复核） |
| **否决**（Q1 否） | 5 条须降为 B 类依赖源或移入假设区 | **大**：A 计数 **21 → 16**，触发 RESEARCH §0 / CHECKLIST §10.1 / CODE_WIKI / 判定表 / M7 hits **全链级联** |

⇒ 否决分支的级联规模，正是本仓坚持「**先上游裁决、再仓内动作**」而非自行改判据的原因。

## 5. R1 登记请求的配套口径（本仓非 git 仓）

| J 判据 | 上游语义 | 本仓适用性 |
|---|---|---|
| J-1 指针存在且已入库 | grep + `git ls-files` | 指针**存在**（受管文档 front-matter `upstream:` 字段）；「已入库」依赖 git ⇒ 本仓**不可复算**（已登记偏离 C-3） |
| J-2 提交已推送 | `git rev-list` | **不适用**（非 git 仓） |
| J-3 版本行一致性 | 副本冻结版本 vs 权威源当前版本 | **通过**：SPEC-PROCESS v1.8.1 / FWK-ASSERTION v1.4.2 / FWK-DECISION-RECORD v1.2 / doc-contract-refactor v2.1，**4/4 与上游 front-matter 一致**（本轮实读） |
| J-4 回流频度 | 窗口内 `git log --grep` 回流标记 | **不适用**（本仓非上游落地侧）；本包若被受理，即为首个 `finance2kg` → 上游回流事件 |

⇒ 建议 R1 与口径裁决**分两步**：先裁 Q1/Q2/Q3（不依赖 CONSUMERS 登记），再由上游决定是否把本仓纳入机器对账面。

### 5.1 本仓侧 J-1~J-4 等价读数面（人工口径变体，只读可复算）

> **为何有这一节**：上游 `downstream_compliance.py` 的 `CONSUMERS` 登记表未收录本仓 ⇒ 本仓符合性状态在**机器面不可见**（预审发现 PR-1）。本节提供**本仓侧的等价读数面**：不改动上游任何判据，只把「本仓在非 git 条件下如何逐项对照 J-1~J-4」写成可复算口径，供上游登记后逐项核对。

| J 判据 | 上游机械口径 | 本仓等价读数面（人工口径变体） | 复算命令 / 位点 | 本仓读数 |
|---|---|---|---|---|
| J-1 指针存在且已入库 | grep + `git ls-files` | **指针存在** = 受管文档 front-matter `upstream:` 字段逐份枚举；**已入库**的等价面 = 文件**实际落盘**（`Test-Path`）+ SHA-256 基线行（`docs/audit/INDEPENDENT_PASS_20261223_BASELINE.sha256` 的本仓段） | `Select-String -Path '%F2K_ROOT%\docs\*.md','%F2K_ROOT%\SPEC_PROCESS.md','%F2K_ROOT%\CODE_WIKI.md' -Pattern '^upstream:'` | 指针 **3 份**（SPEC_PROCESS.md / docs/ASSERTION_EVIDENCE_FRAMEWORK.md / docs/DECISION_RECORD_CONTRACT.md；其余受管文档为本仓自有载体、`upstream: null`）；落盘与哈希基线逐份可复算（本仓基线段 39 行） |
| J-2 提交已推送 | `git rev-list --left-right --count origin/<b>...HEAD` = 0 0 | **无对应面**——本仓无 git、无远端 | —— | **不主张满足 J-2**（偏离 C-3；若上游要求，须先初始化 git，属用户裁决） |
| J-3 版本行一致性 | 副本冻结版本 vs 权威源当前版本 | 本仓钉住值 vs 上游 front-matter `version:` 行 | `Select-String -Path '%SPEC_WORKFLOW_ROOT%\SPEC_PROCESS.md' -Pattern '^version:'`（其余三份同理） | **4/4 一致**（本轮实读） |
| J-4 回流频度 | 窗口内 `git log --grep` 回流标记 ≥1 | 本仓是**源侧**、非落地侧，无「回流落地」判据；等价面 = 提交动作留痕（本包锚 + 提交登记） | 见 §6.1 与 [预审报告](./P018_UPSTREAM_ADJUDICATION_PREREVIEW.md) §5 | **0**（尚未提交）——**不主张满足 J-4** |

⇒ **诚实边界**：本节**不声称本仓满足 J-1~J-4**，只提供上游登记后可比对的读数面；J-2 与 J-4 明确**不主张满足**。

## 6. 回流事件登记预填（ADR-0006 附录 A · 11 字段）

| 字段 | 预填值 |
|---|---|
| 事件 ID | RF-002（若被受理；上游可改号） |
| 日期 | 待受理日 |
| 方向 | finance2kg → 上游 |
| 源侧提交 | 本仓非 git 仓 ⇒ **无 commit 可填**，待上游裁定替代锚（建议以本包文件 SHA-256 作锚） |
| 落地提交 | 待上游落地 |
| 网关 | Discovery/ADR（ADR-0009）立案日 |
| 强度 | 强（2 处上游原文 + 8 个已直取外部锚点 + 616/82/534 机械读数） |
| 边界 | 否 |
| 计入 | 是（**以裁断两问均通过为前提**） |
| 类型 | 正常回流 |
| 备注 | 裁断两问：① 去项目化通用增量？= **是**（A-E1 变体定义对任何消费仓通用）；② 已按决策 4 回流？= **待受理时由上游判定**（本包不自答）——两问的证据对照见 §6.1 |

### 6.1 裁断两问证据对照（预审发现 PR-2 的处置）

> 上游 ADR-0006 附录 A 要求对每个回流候选裁断两问。本节把两问从「空白待判」变成「**证据已备、只差判定位**」——**不替上游作答，也不预判结论**。

| 裁断问 | 上游判据 | 本仓已提供的证据（只读可核） | 仍需上游做的唯一动作 |
|---|---|---|---|
| ① 去项目化通用增量？ | 附录 A 候选表模板第 ① 问 | 本仓发现登记 F2K-DIS-011（层 B 零登记）/ F2K-DIS-012（跨节计数失配）/ F2K-DIS-013（机器面不可见）；本包 §2 的三层偏离结构；§3.2 上游自身实践同形读数（616 / 82 / 534）；§3.3 的 8 条已直取外部锚点 ⇒ 该张力源于**判据形式 × 取证等级两轴正交**，在**任何**消费仓都会出现 | 认定 ①（自答为「是」，证据见左列） |
| ② 已按决策 4 回流？ | ADR-0006 决策 4 + 附录 A 的「源侧提交 / 网关 / 落地提交」三字段 | **源侧锚**：本包 `docs/audit/P018_UPSTREAM_ADJUDICATION_PACKAGE.md`（front-matter `id: F2K-AUDIT-P018-PACKAGE`、version 1.0）——因本包受理前可能继续修订，**提交瞬间的 SHA-256 由上游复算并记录**，本包不写死自引用哈希；**候选形态**：按 ADR-0009 网关受理格式（§7 八项自查）与附录 A 11 字段（§6）成形；**发现前置**：F2K-DIS-011 / 012（已闭环）+ F2K-DIS-013（open——机器面登记请求，见 §5.1 与 §1 R1） | **受理与落表**（立案日 + 落地 commit + 计入判定）——上游动作，本仓不预填 |

## 7. 提交前自检清单（上游受理判据逐条）

| 上游判据 | 自检读数 |
|---|---|
| ADR-0009 五字段强制 | 本包 §1 提供问题与状态；§3.3 提供证据锚点；潜在论文? = 否（工程惯例，非研究裂缝） |
| ADR-0009「单发事件不登记」 | 该口径缺口在本仓跨 3 份文档复现 ⇒ 够格 |
| ADR-0006 附录 A 裁断两问 | §6.1 证据对照：① 证据齐备（自答为「是」），② 只差上游受理落表 |
| ADR-0006 回流窗口 | W2 = [2026-11-15, 2027-02-13)，扫描时点 2027-02-13 ⇒ 受理动作宜早于该时点 |
| DC1 七字段 | 本包 front-matter 齐备（`type: design` / `status: in-review`） |
| ID 命名空间不撞号 | `F2K-AUDIT-P018-PACKAGE`；上游用 `ADR-000N` / `DIS-0NN` / `RF-00N` ⇒ 不撞号 |
| 外部主张带 URL + 引文 | §3.3 逐条带 URL + 引文；未直取者显式标注并排除出判据支撑 |
| 上游零写入 | 592 文件 SHA-256 与基线逐行一致（mismatch = 0） |

## 8. 诚实边界

1. 本包**已于 2026-12-24 提交并被上游受理**（ADR-0012 v1.1 `accepted`；RF-002 计入 = 是）；受理后的下游动作登记为 [PROGRESS](../PROGRESS.md) P-022。
2. §1 的「本仓倾向」是**工程建议**，**不是**上游结论，不得被引用为「上游已同意」。
3. 本包**自身**（提交时的证据状态）不含任何「上游已接受 / 已否决」的断言；上游裁决是**受理后**的独立事实，载于上游 ADR-0012 v1.1（受理批 P-190）与 ADR-0006 附录 A RF-002，本仓据其更新本仓登记（P-018 结案、P-022 执行下游收敛）。
4. §3.3 中 NASEM 2019 与 ACM badging 两条为**摘要级线索**，已显式排除出判据支撑与影响面推理。
5. 层 C 的自认结论曾为**本仓口径**；上游 ADR-0012 §3.3 已**确认**（`url`/`quote` 可 null = 上游框架内 B 类依赖源位）。层 A / 层 B 的问题已由上游裁定为**成立并以三要素为界**；本仓据此收敛，但**上游判据未变**（E1 = 第三方可原样重放）。
6. 本包的证据全部来自只读核验：上游两仓 592 文件哈希基线（**递交前 mismatch = 0**；递交后上游受控变更 11 改 + 2 新，新基线见 [UPSTREAM_BASELINE_20261224.sha256](./UPSTREAM_BASELINE_20261224.sha256)）、上游自带只读检查器实跑、本仓三校验器与 50 项跨节计数对账。
7. **PR-1 / PR-2 的处置结果**：PR-2 的第②问「已按决策 4 回流」已由上游在受理时判定为**是**并入表 RF-002（计入 = 是）⇒ **PR-2 关闭**；PR-1 的 `CONSUMERS` 登记上游**受理但本批不实施**（转 Layer-1 待办）⇒ **PR-1 仍未关闭**，本仓侧等价读数面（§5.1）保留。

## 9. 关联件

- 裁决请求的登记面：[COMPLIANCE_TABLE](../COMPLIANCE_TABLE.md) C-5
- 判据释义适配层：[ASSERTION_EVIDENCE_FRAMEWORK](../ASSERTION_EVIDENCE_FRAMEWORK.md) §1 / §4 / §7
- 取证轮次留痕：[M7 证据账本](../M7_EVIDENCE_LOG.md) §1 样本 10、样本 11、样本 12、样本 13 与样本 14
- 上游哈希基线（递交后重新基线）：[UPSTREAM_BASELINE_20261224.sha256](./UPSTREAM_BASELINE_20261224.sha256)（594 文件；范围规则见 [判定表 §0](../COMPLIANCE_TABLE.md)）
- 上游裁定与入表：上游 ADR-0012 v1.1（`accepted`，P-190）+ ADR-0006 附录 A **RF-002**
- 待办状态：[PROGRESS](../PROGRESS.md) P-018（已结）/ P-020 / P-022
- 预审报告：[P018_UPSTREAM_ADJUDICATION_PREREVIEW.md](./P018_UPSTREAM_ADJUDICATION_PREREVIEW.md)
