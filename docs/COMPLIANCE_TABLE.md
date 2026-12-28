# 上游符合性判定表 · finance2kg

---

id: F2K-COMPLIANCE-TABLE
type: framework
version: 1.35
status: active
date: 2026-12-25
depends: [F2K-SPEC-PROCESS, F2K-ASSERTION, F2K-DECISION-RECORD]
upstream: null
---

> **本表归属**：承上游 ADR-0006 **决策 5**——规范来源集中于上游，**符合性判定表本体归各消费仓**，上游只提供三列格式与骨架生成器（`scripts/downstream_compliance.py --emit-table`）。本仓是 `%SPEC_WORKFLOW_ROOT%` 的**下游消费仓**（见 [ADR-0001](../adr/ADR-0001-finance2kg-as-downstream-consumer.md)），本表由本仓自维护。
> **三列格式**：判据 | 读数 | 结论。
> **判定纪律**：读数须可复算（给命令或给文件位点）；差异**必须在结论列有记录**，不得以"跟随上游"掩盖。
> **上游只读**：本仓**零写入** `%SPEC_WORKFLOW_ROOT%` 与 `%SPEC_RUNNER_ROOT%`。

---

## 0. 上游版本读数（本轮实读，2026-12-24）

| 上游文档 | id | 版本 | 状态 | 日期 | 读数来源 |
|---------|-----|------|------|------|---------|
| 流程宪法 | SPEC-PROCESS | **v1.8.2** | active | 2026-12-24 | front-matter |
| 文档契约方案 | doc-contract-refactor | **v2.1** | verified | 2026-12-08 | front-matter |
| 断言证据框架 | FWK-ASSERTION | **v1.5.0** | active | 2026-08-17（v1.5 落点 2026-12-24） | front-matter |
| 回流登记 | ADR-0006（决策 4 / 附录 A） | **v1.13** | accepted | 2026-12-24 | front-matter |
| 裁决载体 | ADR-0012（A-E1 变体裁定） | **v1.1** | accepted | 2026-12-24 | front-matter |
| 决策记录契约 | FWK-DECISION-RECORD | **v1.2** | active | 2026-12-04 | front-matter |
| 符合性检查器 | `scripts/downstream_compliance.py` | —— | 只读 | —— | J-1~J-4 判据来源 |
| 工具真值源 | `tools/spec_runner/` | ≥ 1.11.1 | 新接入 | —— | step-gate / verify-anchor |
| 旧 runner | `%SPEC_RUNNER_ROOT%` | —— | **FREEZE** | —— | 只读历史存档，不接收新 session |

> **本仓钉住值**：SPEC-PROCESS v1.8.2 / doc-contract-refactor v2.1 / FWK-ASSERTION v1.5.0 / FWK-DECISION-RECORD v1.2 / ADR-0006 v1.13 / ADR-0012 v1.1（见 [SPEC_PROCESS §0](../SPEC_PROCESS.md) 的上游版本钉住行）。
> **取数方法（可复算）**：各行版本值均取自上游文件 front-matter 的 `version:` 行——复算命令 `Select-String -Path '%SPEC_WORKFLOW_ROOT%\SPEC_PROCESS.md' -Pattern '^version:'`（其余各份同理，只换路径）；本轮实读日期 2026-12-24。

> **上游变更登记（2026-12-24）**：本仓 P-018 裁决包已于 2026-12-24 由上游受理（[源项目·ADR-0012](%SPEC_WORKFLOW_ROOT%/adr/ADR-0012-assertion-a-e1-local-replayable-variant.md) v1.1 `accepted`，受理批 P-190；[源项目·ADR-0006](%SPEC_WORKFLOW_ROOT%/adr/ADR-0006-assertion-framework-dual-copy-authority.md) 附录 A 入表 **RF-002**，计入 = 是，窗口 W2）。⇒ 上游仓发生**受控变更**：11 个文件被改 + 2 件新增（ADR-0012、`specwf-p190-20261224.jsonl`）。**旧基线（20261223）自此 mismatch = 11，不再代表「零写入」**；新基线见 [UPSTREAM_BASELINE_20261224.sha256](./audit/UPSTREAM_BASELINE_20261224.sha256)（**范围规则**：上游两仓全量文件，**排除** `.git` 与 `__pycache__` 目录 ⇒ **594 行**（上游 538 + 旧 runner 56），行格式 `<SHA-256 大写>  <绝对路径>`，按哈希升序；**本仓文件段不在新基线内**——旧基线的本仓 39 段仍留作历史留痕）。本轮复算：594 行逐行比对 **mismatch = 0**。该变更**不是本仓写入**——递交为人工动作。**源侧锚须区分两个时点**：上游 ADR-0012 §4.1 记录的是**递交时刻**的 SHA-256（裁决包 `08C3E3BB…8238E` / 预审报告 `96EE8D6F…9444`）；**本轮裁定落地修订后**（两件 v1.0→v1.1：状态转 verified、补受理结果、修正相对链接层级、补新基线引用；**2026-12-24 第二轮审查修正后 v1.1→v1.2**：补 `源项目·` 档位前缀 + 发现编号迁 `F2K-DIS-` 前缀）当前哈希已不同（2026-12-24 复算：裁决包 `55595994…32BF` / 预审报告 `A3BE956A…53E7`）⇒ 上游 §4.1 **不追溯**，递交时锚以其记录为准。

## 1. J-1 ~ J-4（上游 ADR-0006 §D 判据）

| 判据 | 读数 | 结论 |
|------|------|------|
| J-1 指针存在**且已入库** | 本仓**不复制**上游文档正文，只以适配层 + front-matter `upstream` 字段声明指针；2026-12-26 本仓 git 化（main，[ADR-0006](../adr/ADR-0006-git-initialization-and-sanitized-publishing.md)）后指针文件**均已入库**（初始快照 commit e679eba）——git 化前的等价读数面见 [裁决包 §5.1](./audit/P018_UPSTREAM_ADJUDICATION_PACKAGE.md)**（指针枚举 + 落盘 `Test-Path` + SHA-256 基线行） | **已满足（入库面于 2026-12-26 git 化后成立，ADR-0006）**——指针存在性由 DC1 `upstream` 字段 + RESEARCH 附录 A 的档 2 标注承载；差异登记 C-2；上游 `CONSUMERS` 登记本仓后即可与本仓等价读数逐项对照（预审发现 PR-1，**未关闭**；上游 ADR-0012 §4.3 已**受理**该登记请求并转 Layer-1 待办，本批不实施） |
| J-2 提交**已推送** | 2026-12-26 用户裁决落地（ADR-0006）：真值仓 git 化（main，初始快照 commit e679eba）；**推送面 = 脱敏发布仓**（C-9 双仓口径：sanitizer 机械投影 → github.com/StormstoutLau/finance_ontology，真值仓自身永不外推） | **按双仓口径满足**——真值仓 commit（main 逐轮）+ 发布仓 push（2026-12-28 远端重建 SHA-1 格式后首推达成：2d87ff3，force 覆盖建仓占位；远端 SHA-256 问题经用户删仓重建解决）；C-3 已裁决并执行、C-9 登记发布仓为唯一 GitHub 出口（git 化前的等价读数面仍留痕裁决包 §5.1） |
| J-3 版本行一致性 | 本仓钉住值 vs 上游 front-matter：SPEC-PROCESS 1.8.2 / doc-contract 2.1 / FWK-ASSERTION 1.5.0 / FWK-DECISION-RECORD 1.2 —— **四项全一致** | **一致**（2026-12-24 实读，无差异；ADR-0006 v1.13 与 ADR-0012 v1.1 同步钉住） |
| J-4 回流频度 | 本仓回流周期 = 季度（[PROGRESS](./PROGRESS.md) P-015）；建仓以来回流 **0 次**，观测窗**未满**；本仓是**源侧**（非落地侧），J-4 无对应面——等价读数面见 [裁决包 §5.1](./audit/P018_UPSTREAM_ADJUDICATION_PACKAGE.md)，本仓**不主张满足 J-4** | **未满窗不判负**——不判定通道失效 |

## 2. 文档契约 DC1 ~ DC6

| 判据 | 读数 | 结论 |
|------|------|------|
| DC1 七字段 front-matter | **受管面 = 全仓带 front-matter 的 .md 减去 `spec/templates/` 六份上游模板**（口径写死，便于复算），计 **33** 个（第三轮审查处置轮 30 → P-014 解除轮新增 ADR-0007 与 B0 细化设计 = 32 → B1 启动轮新增 B1 细化设计 = 33），全部具备 `id / type / version / status / date / depends / upstream`；历史快照件（根目录 `*_v1.0.md` / `*_v1.1.md`）按上游 P-173 补注**不入契约面** | **通过**（`dc_validator` M2 读数） |
| DC2 状态词表 | 全部受管文件 type / status 落在 DC2 词表内；CHECKLIST 实例走 `pending / accepting / accepted` 副轴 | **通过**（M2） |
| DC2.1 任务态四取值 | `docs/PROGRESS.md` 状态列主 token ∈ {done, in-progress, blocked, pending}；位点单来源（人工列）；11 行 done 附带时点与交付说明文本（P-012 起形态，第三轮审查 F-03 / F-04 检出后于 PROGRESS 头部显式登记为允许附注形态——主 token 判定，附注不改变任务态） | **通过（附注形态显式登记）**（人工位点 + 第三轮复判） |
| DC3 引用四档 | 档 1 全部可解析；档 2 **20 处**（全仓跨仓 markdown 链接逐条枚举：RESEARCH 附录 A 4 + IMPLEMENTATION §11.2 3 + SPEC_PROCESS 头部 1 + 断言框架适配层 2 + 判定表 4 + P018 裁决包 2 + P018 预审报告 2 + RESEARCH §2.4 1 + 第一轮审查报告处置引文 1），**20 处全部带 `源项目·` 前缀**且目标可解析；档 3 **零**；档 4 本机外部仓一律行内代码承载 | **通过**（M5 检档 1 相对链接可解析；档 2 计数为人工实读，口径 = 档位前缀**链接**数，非命中行数；本轮复算：全仓 `](F:/` 跨仓链接 20 处，带前缀 20 / 无前缀 0） |
| DC4 命名空间登记 | 登记表落 [SPEC_PROCESS §5](../SPEC_PROCESS.md)；仅稳定 ID 入册，实例级（A/B/C、E1–E5、H#、样本号）不入册；本仓 ADR 的 front-matter `id` 为 `F2K-ADR-000N`（文件名与标题沿用 `ADR-000N`，见 C-1），与上游 `FWK-`/`ADR-`/`DIS-`/`RULE-` **不重号** | **通过（2026-12-28 第三轮复判）**（M3 核仓内唯一 + 人工核跨仓；M3 不覆盖跨仓撞号——首轮 ADR id 撞号已改号、第二轮发现编号迁 `F2K-DIS-` 前缀（C-6）；**第三轮 F-05 / F-06 检出 §5 登记表滞后（ADR-0006 / DIS-001~025 / 三个新命名空间行 / 任务号前缀口径）后同批补齐**，处置留痕见 C-6） |
| DC5 版本引用一致性 | DESIGN「基于调研 v1.14」= RESEARCH front-matter 1.14；IMPLEMENTATION「基于设计 v1.19」= DESIGN 1.19、「基于调研 v1.14」= RESEARCH 1.14；CHECKLIST「基于实施 v1.17」= IMPLEMENTATION 1.17 | **通过**（M6） |
| DC6 实施复用证据五节 | 上游触发条件为「feature 关联 P≥187」，本仓 PROGRESS 编号自 P-001 起，**机械不触发**；本仓**自愿**按五节落地（外部方案扫描 / 源码级锚点 / 复用决策 / 集成与回退 / 验证锚点） | **自愿合规**——差异登记 C-4 |

## 3. 断言与证据层

| 判据 | 读数 | 结论 |
|------|------|------|
| A 事实类须 URL + 原文引文 | RESEARCH §2 登记 62 条 = 外部一手权威 56 + 外部二手权威 1 + **本机可复算（A-E1 变体）5**。外部 57 条：URL + 可 grep 引文齐备（P-011 / P-012 / P-032 ~ P-037 及续轮取证后并经 curl + `grep -F` 机械逐字复验）→ **通过**；本机 5 条（A-17~A-21）：以可重放命令 + 读数承载，**无 URL / 引文**——上游 ADR-0012 v1.1 已裁定该形态为 **A-E1 本机可复算变体**并**以三要素为界**，本仓已逐条补齐复算协议 / 固定环境 / 内容锚（[RESEARCH](../spec/finance2kg-knowledge-engineering/RESEARCH.md) §2.4）⇒ **不再作为偏离登记**（C-5 转处置记录），**残余诚实边界**保留（本地路径资产的内容锚保证同一性、不保证外部可得性）→ 已登记为 [发现](./discoveries/README.md) **F2K-DIS-014** / 待办 P-024；**源质量与交叉验证轴已落地**（C-7，2026-12-25 M7 样本 26——适配层生效词表 + RESEARCH §2.5 + M7 §6/M10）；**材料处理轴已落地**（C-8，同批——适配层 §3.1 + RESEARCH §2.5 四列 + M7 §7/M11）；两条 F2K-DIS-017 / 018 / 019 已转 `resolved`（样本 26） | **外部 57 条通过（T1 56 + T2 1——第三轮审查 F-07 检出结论列滞留后刷新）**；本机 5 条按上游裁定与三要素登记（见 C-5 与 §6.1） |
| B 推断类须推理链 + 依赖源 A 级证据 | RESEARCH 附录 B 登记 10 条，每条含 `chain` 与 `deps`（A 级证据编号） | **通过** |
| C 判断类须 rationale + 假设声明 | RESEARCH §3.4 登记 6 条，每条含 rationale 与假设声明 | **通过**（C 类不对账，承上游 DR-2） |
| 假设区严格隔离 | 附录 C 登记 2 条假设（H3 / H7——P-011 取证轮原 16 条中 11 条升级为 A-22 ~ A-35；P-037 调研轮 H2 / H13 / H14 升级或闭合退出，P-037 续轮 H3 转**不可判定**（六通道探测四零命中二不可静态 + 历史报告自证，L0/L1 判否）、H7 **待查证**（阈值校准挂实施期 M-2，批次规划 §4））；正文无假设条目被当作结论引用 | **通过**（全覆盖终验 grep，不抽样） |
| 双源规则 | 本轮未达 A 级的外部主张**一律降级**进假设区，不作论据；A-16（T2 来源）显式声明"不得单独支撑阻断性断言"；RESEARCH 全文 `[单源-待二核]` 实测 **0 处**（核数命令见 [断言框架适配层](./ASSERTION_EVIDENCE_FRAMEWORK.md) §2） | **通过** |
| 统计声明 = 机械重数 | RESEARCH §0 声明 62 / 10 / 2，与机械重数逐项一致；CHECKLIST §10.1 声明 56 / 52 / 0 / 4，算术自洽 | **通过**（M4） |

## 4. 决策记录层

| 判据 | 读数 | 结论 |
|------|------|------|
| 十字段齐备 | 6 份 ADR 均含 `## 决策记录（record_decision 字段映射）` 节，十字段（category / scenario / reasoning / outcome / confidence / entities / decision_maker / metadata / valid_from / valid_until）齐备 | **通过** |
| 汇总登记 | [决策登记](./decisions/DECISION_REGISTRY.md) 登记 30 条决策（含 DEC-028 / DEC-029 / DEC-030——DEC-030 = 解除交付边界进入 B0 实施启动，2026-12-28），单一检索面 | **通过** |
| category 词表 | 使用上游三类 + 本仓一类 `compliance_deviation` | **通过**（本仓扩展已登记） |

## 5. 派生视图层

| 判据 | 读数 | 结论 |
|------|------|------|
| 视图与真值源一致 | `CODE_WIKI.md` stats 机读块的 declared 与文件系统机械重数逐项一致（spec feature 1 / ADR 8 / dev-log 4 / scripts 4 / templates 6 / hooks 3 / progress 39） | **通过**（repo_stats） |
| 树与索引无缺登无幻影 | §2.1 树登记的 spec 子目录与 `spec/` 实际枚举一致；§9 索引行双向对齐；树前已**声明省略规则**（历史快照链 / 解释器瞬时产物 / 上游模板清单以目录列示） | **通过**（rs-list） |
| M7 账本表算术 | 样本表 53 行、分桶表行列算术自洽（形态 II 合计 141 = 基线 0 + 样本列和 141）、hits 块与机械重数一致 | **通过**（m7_stats） |
| 证据账本是唯一活载体 | M7 §1 为核验轮次唯一登记处；CODE_WIKI §6 与 CHECKLIST §9 仅为派生视图 | **通过** |

## 6. 登记偏离（C-1 ~ C-9）

> **偏离处置原则**：偏离不等于违规。**能改且该改的改**；不改的**必须登记**（上游 ADR-0006 §D J-3："差异须在判定表 C-2 列有记录"）。本表 C-2 列即"结论"列。

| 编号 | 偏离 | 判据 | 读数 | 结论（处置） |
|------|------|------|------|-----------|
| C-1 | 四件套文件名为 `RESEARCH.md` 等，而非 DC1 举例的 `<FEATURE>_<DOCTYPE>.md` 大写下划线形 | DC1 命名规则 | 上游模板（`spec/templates/`）与上游 38 个 feature 目录的实际形态均为 `RESEARCH.md`；全局唯一性由 front-matter `id` 承载，`dc_validator` M3 **按 id 判重、不判文件名** | **不整改（登记）**——跟随上游实际形态；改文件名会使本仓与上游四件套管道不可互换 |
| C-2 | 未复制上游 AEF 与决策记录契约全文，改用**适配层 + `upstream` 指针** | ADR-0006 决策 5 / DC1 `upstream` 字段 | 上游 AEF v1.5.0、契约 v1.2 为权威源，只读；本仓适配层登记"判据落到哪个文件、哪个位置、由哪个校验器对账" | **不整改（登记）**——避免副本漂移；副本漂移正是上游反复治理的失效模式 |
| C-3 | 本仓**无 git 版本控制**，J-2（提交已推送）判据无对应面 | J-2 | 2026-12-26 前：非 git 仓；之后：git 仓（main，[ADR-0006](../adr/ADR-0006-git-initialization-and-sanitized-publishing.md)） | **已裁决并执行（2026-12-26，ADR-0006）**——真值仓 git 化（main、.gitattributes 字节精确 `* -text`、单一快照不伪造逐轮历史、提交门禁 = 三校验器）+ 双仓脱敏发布（发布仓 = sanitizer 机械投影，C-9）；P-023 的「非 git 仓人工口径变体」前置同步消失 |
| C-4 | DC6 机械触发条件（上游 P≥187）在本仓不成立 | DC6-1 | 本仓 PROGRESS 编号自 P-001 起，最高 P-039 < 187（第三轮审查 F-12 检出后刷新） | **自愿合规（登记）**——五节结构已在 IMPLEMENTATION §11 落地；不通过抬高编号来"触发"门禁 |
| C-5 | A 类断言的「本机可复算（A-E1）」变体：A-17~A-21 以 E1 可重放命令 + 读数承载，**不带 URL / 原文引文**；读数含本机私有路径，**第三方不可原样重放** | 上游 FWK-ASSERTION **v1.5.0** §1 + **§1.1**（A 类证据形式增列 A-E1 本机可复算变体；三要素定义与只前向）+ 上游 SPEC_PROCESS **v1.8.2** E1 行（可重放性 = 第三方可原样重放；A-E1 三要素约束，缺内容锚不得标 E1）；上游两轴正交——断言强度 × 取证等级 | RESEARCH §2.3 五条本机断言均为可重放读数（PowerShell `Test-Path` / `Get-ChildItem` / `Get-Item`），零外部依赖；**2026-12-24 复核**：上游 E2 实测指出「复算协议仅节级声明、固定环境未写明、内容锚缺」⇒ 本轮已按上游三要素逐条补齐（[RESEARCH](../spec/finance2kg-knowledge-engineering/RESEARCH.md) §2.4），内容锚齐备后满足上游 E1 资格条件；判据释义的外部锚点（原文级取证）：reproducible-builds 定义「given the same source code, build environment and build instructions, any party can recreate bit-by-bit identical copies of all specified artifacts」（https://reproducible-builds.org/docs/definition）、SLSA 构建溯源「a build that takes a git repository URI as a parameter might record the specific git commit that the URI resolved to as a dependency」（https://slsa.dev/spec/v1.2/build-provenance） | **上游已裁 + 本仓已按三要素收敛（不改标签、不改判据）**——上游 [源项目·ADR-0012](%SPEC_WORKFLOW_ROOT%/adr/ADR-0012-assertion-a-e1-local-replayable-variant.md) v1.1 `accepted`（受理批 P-190，2026-12-24）：**Q1 是**（A 类增列 A-E1 本机可复算变体，**A 标签与 A 计数口径不变**）／**Q2 成立子形态、以三要素为界**（复算协议 + 固定环境 + 内容锚齐备才可标 E1，缺内容锚不得标 E1）／**Q3 是**（`sources[].url` / `sources[].quote` 可 null = 上游框架内 B 类依赖源位，非本仓缺陷）；[源项目·ADR-0006](%SPEC_WORKFLOW_ROOT%/adr/ADR-0006-assertion-framework-dual-copy-authority.md) 附录 A 入表 **RF-002**（计入 = 是，窗口 W2）。**本仓侧落地**：5 条按三要素逐条补齐（[RESEARCH](../spec/finance2kg-knowledge-engineering/RESEARCH.md) §2.4：复算协议 / 期望读数 / 判读规则 / 内容锚——内容锚 = commit `%TEXTBOOK_ROOT%@e2b4fbd` 或内容 SHA-256 清单哈希）⇒ **层 A / 层 B 的关闭条件已满足**，C-5 由「待裁决」转为「已按上游判据收敛」。上游自身实践同形读数 616 / 82 / 534（大小写敏感口径 79 / 537，见上游 ADR-0012 §4.4 口径注；复算：`Get-ChildItem '%SPEC_WORKFLOW_ROOT%\spec' -Recurse -Filter RESEARCH.md` 后逐行匹配 `【A】` 与 http）——**本次已修正原复算命令的双反斜杠笔误**（旧写法复制即不可执行）；R1（CONSUMERS 登记）上游**受理但本批不实施**（转 Layer-1 待办 ⇒ PR-1 仍未关闭）。**残余诚实边界**：A-17 / A-18 / A-20 / A-21 的被引资产为**本地路径资产**，内容 SHA-256 锚可判定「同一性」但不保证外部第三方的「可得性」；A-19 因 `%TEXTBOOK_ROOT%` 是 git 仓（commit `e2b4fbd`）可得性最强；**上游 §6 后果条款**：C-5 **可按三要素关闭**（下游补锚后），且下游须**自行**更新判定表 C-5 与派生视图（上游零写入下游）⇒ 本仓三要素齐备比例 = **5/5**；**上游 §7 闸门触发条件**：出现「未带三要素却标 A-E1」≥1 例 ⇒ 重审是否加机械校验（当前不接门禁）；**残余边界登记面见 §6.1**（F2K-DIS-013 ~ F2K-DIS-016，4 条 open） |

| C-6 | 本仓发现日志曾占用上游 `DIS-` 命名空间（`DIS-001~020`），与上游 `%SPEC_WORKFLOW_ROOT%\docs\discoveries\README.md` 的 `DIS-007~010`（及 001–006 留源项目）**同号不同义** | DC4 命名空间登记 + 本仓 ADR-0004「稳定 ID 统一 `F2K-` 前缀、不与上游重号」 | 上游 README 明写「本仓序列自 007 起」；本仓 `DIS-007~010` 曾与上游 4 条**逐号不同义**；经 2026-12-24 第二轮双基座交叉审查轮检出（M7 样本 18 / 本表 §2 DC4 行） | **已整改（登记留痕）**——本仓发现编号**全序列**迁至 `F2K-DIS-001~020`（与 ADR id 的 `F2K-ADR-` 改号先例一致），全链 115 处引用同步；**残余已闭环**：历史审计制品按「不改历史正文」保留迁移前编号 ⇒ 跨仓解析歧义登记为 **F2K-DIS-020**，已于 M7 样本 19 结案（别名对照表 + 5 件历史制品「编号已迁移」注记） |
| C-7 | 本仓在 AEF 证据形式之外自持**源质量轴（Q1–Q5）与主张级交叉验证轴（X）**：外部断言除 T 层外另记 Q 层与独立性组，阻断性断言须双独立组 + ≥1 Q1 + 跨载体类型 | 上游 AEF v1.5.0 未规定源质量层级与主张级交叉验证（只规定证据形式与可重放性）⇒ 属下游自持补充（上游 ADR-0006 决策 5，判定表本体归本仓） | 已落地登记面（2026-12-25，M7 样本 26）：适配层 §2.1–2.4 / §3 生效词表 + RESEARCH §2.5 逐条登记（32 条回填）+ M7 §6 交叉验证矩阵与 M10 门禁定义；M10 机械执行属 P-014 实现期 | **自愿增强（登记）**——不改上游判据；提案经评审修改后采纳（DEC-024，M7 样本 25） |
| C-8 | 本仓自持**材料处理轴**（五闸 / 四层真伪判别 / 四个不可识别标记 / 可压与不可压清单）：外部断言另记载体类型 / 清洗日志 / 增量四态 / span 锚 | 上游 AEF v1.5.0 与 SPEC_PROCESS v1.8.2 未规定材料处理过程（只规定证据形式与可重放性）⇒ 属下游自持补充 | 已落地登记面（2026-12-25，M7 样本 26）：适配层 §3.1 生效词表 + RESEARCH §2.5 四列逐条登记 + 附录 C 状态三态分列（修复「不可判定与已证伪同形」）+ M7 §7 材料处理登记与 M11 门禁定义；M11 机械执行属 P-014 实现期 | **自愿增强（登记）**——不改上游判据；提案经评审修改后采纳（DEC-025，M7 样本 25） |
| C-9 | 本仓自持**双仓脱敏发布结构**：真值仓（含真实本机路径，永不外推）+ 发布仓 = `scripts/sanitizer.py` 机械脱敏投影，对 GitHub 的**唯一出口** | 上游 AEF / SPEC_PROCESS 未规定下游消费仓的发布通道形态 ⇒ 属下游自持补充 | 已落地（2026-12-26，ADR-0006）：sanitizer 投影（9 条路径映射 × 2 分隔符形态、发布面排除清单 6 件（第三轮 RAW 入册后——逐字证据档案脱敏即失真，同基线件无效载荷逻辑）、敏感扫描白名单 4 串——显式登记于脚本源码；PUBLISHING §3 曾缺反斜杠形态串的登记（第三轮审查 F-13 / F-15 检出），本轮补登记后 4 串与常量逐条对齐）+ 推送门禁（投影后敏感残留**零命中**才放行，迭代收敛 17 → 2 → 0 全程留痕）；每治理轮收尾追加「真值仓 commit → 投影 → 发布仓 push」固定步骤 | **自愿增强（登记）**——不改上游判据；真值源单点在真值仓（与 C-2 反副本漂移同哲学） |

### 6.1 残余边界与未落地缺口登记（**均为 open，各挂待办；不得宣称已关闭**）

| 编号 | 边界 | 状态 | 处置 / 关联 |
|------|------|------|-----------|
| F2K-DIS-013 | 上游 `CONSUMERS` 登记本批不实施 ⇒ 本仓符合性状态在机器面不可见 | open | 上游已受理并转 Layer-1（上游 ADR-0012 §4.3）；本仓侧等价读数面见裁决包 §5.1；待办 [P-023](./PROGRESS.md) |
| F2K-DIS-014 | 本机 A-E1 断言的**外部可得性**：内容锚只保证同一性，不保证第三方可得性 | open | 待办 [P-024](./PROGRESS.md)（内容锚外部化：版本化归档 DOI / SWHID / 权威发布通道）；达成前持续标注「同一性 ≠ 可得性」 |
| F2K-DIS-015 | NASEM 2019 与 ACM badging 两条已由上游补直取，但未并入本仓正文 | open | 待办 [P-025](./PROGRESS.md)（并入须同批评审 A / H 计数口径） |
| F2K-DIS-016 | 上游 ADR-0012「只前向」条款 ⇒ 上游存量无 URL 的 A 类行不追溯 | open | 本仓**不可关闭**；按季度回流复核 [P-015](./PROGRESS.md) |


> **本表范围**：登记**自 M7 样本 15 起**正式登记为残余边界 / 未落地缺口的 4 条（F2K-DIS-013 ~ F2K-DIS-016——均为早期上游可得性与登记类边界；F2K-DIS-021 / F2K-DIS-022 / F2K-DIS-023 / F2K-DIS-024 / F2K-DIS-025 已分别随 P-032 / P-033 / P-034 / P-035 / P-036 调研轮（M7 样本 32 / 33 / 34 / 37 / 38）转 `resolved` 移出本表），逐条 `open` 且各挂待办；**F2K-DIS-017 / 018 / 019 已随 P-026 / P-027 落地轮转 `resolved`（M7 样本 26）并移出本表**；F2K-DIS-001 / F2K-DIS-002 / F2K-DIS-003 已结案转 `resolved`、F2K-DIS-006 仍为 `open`，均以发现日志 + 待办（P-014）为登记面，**不入本表**。
> 登记面：发现日志见 [discoveries/README.md](./discoveries/README.md)；轮次留痕见 [M7 证据账本](./M7_EVIDENCE_LOG.md) §1 样本 15 / 样本 16 / 样本 17 / 样本 18 与 §4「残余诚实边界」条（本表行数与该条声明数**同源**，须逐轮同步）。

## 7. 复核流程与频度

1. **频度**：季度回流（[PROGRESS](./PROGRESS.md) P-015）。
2. **步骤**：① 重跑三校验器取读数 → ② 比对上游版本行与本仓钉住值（J-3）→ ③ 差异写入本表 C-2 列并更新 §0 版本读数 → ④ 在 [M7 证据账本](./M7_EVIDENCE_LOG.md) 追加样本行 → ⑤ 派生视图同步（CODE_WIKI §6 / PROGRESS 三域表）。
3. **触发式复核**：上游 ADR-0006 失效条件重审到期、上游规范出现结构性变更、本仓制品形态变更（新增 feature 目录 / 新增 ADR）。
4. **固定刷新清单**（第三轮审查观察采纳，M7 样本 44）：每轮治理收尾对照刷新——§2 DC1 受管面计数 / §3 A 类行外部条数与结论 / §3 假设区行状态 / §3 统计声明行 / §4 决策登记条数 / §6 标题区间 / C-4 最高任务号 / §2 DC5 引用行 / §1 J-2 状态——跨轮易漂移读数曾连续多轮复发（样本 21 / 29 / 37 / 40 / 41 / 44）。
5. **机械可复核性**：上游 `python scripts/downstream_compliance.py` 可对消费仓复算 J-1~J-4；本仓 J-2 按双仓口径记录于 §1（真值仓 commit 达成；发布仓 push 暂缓——远端哈希格式问题，用户侧动作；git 化前旧口径已于第三轮审查 F-14 检出后删除）。