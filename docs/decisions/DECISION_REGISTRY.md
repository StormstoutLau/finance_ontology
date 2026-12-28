# 决策记录登记表 · finance2kg

---

id: F2K-DECISION-REGISTRY
type: framework
version: 1.8
status: active
date: 2026-12-25
depends: [F2K-DECISION-RECORD]
upstream: null
---

> **契约来源**：`%SPEC_WORKFLOW_ROOT%\docs\DECISION_RECORD_CONTRACT.md`（FWK-DECISION-RECORD v1.2，权威源，只读）；本仓适配层见 [DECISION_RECORD_CONTRACT.md](../DECISION_RECORD_CONTRACT.md)。
> **本表是全仓决策的单一检索面**：每条决策的十字段详情在其载体文件内（ADR 载于 `## 决策记录（record_decision 字段映射）` 节，样本载于 [M7 证据账本](../M7_EVIDENCE_LOG.md) §1）。

---

## 1. 决策清单

| 登记号 | category | 载体 | outcome | confidence | decision_maker | valid_from | valid_until |
|--------|----------|------|---------|------------|----------------|------------|-------------|
| F2K-DEC-001 | adr | [ADR-0001](../../adr/ADR-0001-finance2kg-as-downstream-consumer.md) | 在 `%F2K_ROOT%` 自建同构 Spec 结构，上游零写入，判定表归本仓 | 0.9 | Mavis + 用户裁决 | 2026-12-23 | null |
| F2K-DEC-002 | adr | [ADR-0002](../../adr/ADR-0002-assertion-grading-and-evidence-ledger.md) | 断言强度统一 A/B/C，取证用 T1–T4 与 E1–E5，登记集中于 RESEARCH | 0.9 | Mavis | 2026-12-23 | null |
| F2K-DEC-003 | adr | [ADR-0003](../../adr/ADR-0003-design-only-delivery-boundary.md) | 交付形态锁定仅设计文档；Step 9 显式登记不适用 | 0.9 | Mavis + 用户确认 | 2026-12-23 | null |
| F2K-DEC-004 | adr | [ADR-0004](../../adr/ADR-0004-namespace-registration.md) | 稳定 ID 统一 F2K- 前缀；决策锚点 DA-*、盲区 BS-* | 0.9 | Mavis | 2026-12-23 | null |
| F2K-DEC-005 | adr | [ADR-0005](../../adr/ADR-0005-adopt-spec-workflow-validators.md) | 原样复用上游三校验器与模板；框架以适配层接入 | 0.9 | Mavis | 2026-12-23 | null |
| F2K-DEC-006 | progress_ruling | [PROGRESS](../PROGRESS.md) P-010 | 终验采用"三校验器 + 全覆盖终验 grep（不抽样）"，禁用抽样 | 0.9 | Mavis | 2026-12-23 | null |
| F2K-DEC-007 | compliance_deviation | [COMPLIANCE_TABLE](../COMPLIANCE_TABLE.md) C-1 ~ C-4 | 4 项偏离登记而非整改；理由见各条 | 0.9 | Mavis | 2026-12-23 | null |
| F2K-DEC-008 | m7_sample | [M7 证据账本](../M7_EVIDENCE_LOG.md) 样本 9 | 采纳异基座独立审查的 17 条发现（2P1 + 15P2）与 5 条 P3 观察；作者侧逐条复核后处置，驳回 0 条、部分驳回 1 项、处置方式调整 1 项 | 0.9 | 审查臂 `opencode/deepseek-v4.1-flash-free`（DeepSeek 系）+ 作者侧 Mavis | 2026-12-23 | null |
| F2K-DEC-009 | compliance_deviation | [COMPLIANCE_TABLE](../COMPLIANCE_TABLE.md) C-5 | A 类断言的「本机可复算（A-E1）」变体登记为偏离：不改判据、不改等级标签，待上游裁决 | 0.9 | Mavis | 2026-12-23 | 2026-12-24 |
| F2K-DEC-010 | compliance_deviation | [COMPLIANCE_TABLE](../COMPLIANCE_TABLE.md) C-5 层 B | C-5 按层 A / 层 B / 层 C 三层重写；层 B（上游 E1「第三方可原样重放」口径）在本仓单方写实登记，不改判据、不改等级标签，上游裁决仍待 P-018 | 0.9 | Mavis | 2026-12-23 | 2026-12-24 |
| F2K-DEC-011 | m7_sample | [M7 证据账本](../M7_EVIDENCE_LOG.md) 样本 10 | 登记外部锚点取证 + 跨节计数对账轮：5 条发现（4P2 + 1P3）、3 处形态 II 复发（计数 ×3），派生视图同步；外部锚点只引已直取来源，NASEM / ACM 原页未直取故不引用 | 0.9 | Mavis | 2026-12-23 | null |
| F2K-DEC-012 | compliance_deviation | [裁决包](../audit/P018_UPSTREAM_ADJUDICATION_PACKAGE.md) | 以 Discovery/ADR 网关格式提出 C-5 裁决请求（Q1 证据形式 / Q2 可重放性口径 / Q3 轴向错置 + R1 登记请求）；**提交动作待人工执行**，本仓对上游两仓零写入 | 0.9 | Mavis | 2026-12-23 | null |
| F2K-DEC-013 | m7_sample | [M7 证据账本](../M7_EVIDENCE_LOG.md) 样本 11 | 登记只读预审轮：6 条发现（3P2 + 3P3）、2 处形态 II 复发（映射闭合 ×2）；预审通过，但发现上游 CONSUMERS 未登记本仓（F2K-DIS-013），提交须按预审报告 §4 六项条件就位 | 0.9 | Mavis | 2026-12-23 | null |
| F2K-DEC-014 | m7_sample | [M7 证据账本](../M7_EVIDENCE_LOG.md) 样本 12 与样本 13 | 登记 P2 修正 + 只读预审复跑轮（样本 12：5 条发现 3P2 + 2P3、1 处形态 II 复发 映射闭合 ×1）与级联终验轮（样本 13：17 条发现 17P2、17 处形态 II 复发 计数 ×17——派生视图欠账 16 处 + 判定表 §6 标题区间失配 1 处）；PR-1 / PR-2 的**仓内可完成部分**已做（裁决包 §5.1 等价读数面 + §6.1 裁断两问证据对照），**根因仍在上游 ⇒ 两项未关闭**，状态改为「证据已备、待上游动作」；PR-4 源侧锚规则改为「提交瞬间由上游复算 SHA-256」，不写死自引用哈希 | 0.9 | Mavis | 2026-12-24 | null |
| F2K-DEC-015 | compliance_deviation | [裁决包](../audit/P018_UPSTREAM_ADJUDICATION_PACKAGE.md) / [判定表](../COMPLIANCE_TABLE.md) C-5 | 采纳上游 ADR-0012 v1.1 裁定：A-E1 本机可复算变体**成立**，但**以三要素为界**（复算协议 + 固定环境 + 内容锚齐备才可标 E1，缺内容锚不得标 E1）；本仓 5 条本机断言（A-17~A-21）逐条补齐三要素，**A 标签与 A 计数口径（21）不变**，不降级、不移假设区；**取代 DEC-009 / DEC-010 的待裁决状态**（二者 `valid_until` = 2026-12-24，正文不改） | 0.9 | Mavis | 2026-12-24 | null |
| F2K-DEC-016 | progress_ruling | [PROGRESS](../PROGRESS.md) P-022 / [判定表](../COMPLIANCE_TABLE.md) §0 | 上游受理本仓裁决包后仓内发生**受控变更**（11 文件改 + 2 新增）⇒ 旧基线（20261223）**不再代表「零写入」**；改按「上游变更登记」记账并出**新基线** `docs/audit/UPSTREAM_BASELINE_20261224.sha256`（上游两仓 594 文件）；递交与受理均为**人工动作**，本仓对上游写入权仍为零 | 0.9 | Mavis | 2026-12-24 | null |
| F2K-DEC-017 | m7_sample | [M7 证据账本](../M7_EVIDENCE_LOG.md) 样本 14 | 登记裁定落地轮：6 条发现（5P2 + 1P3）与 5 处形态 II 复发（计数 ×2 = A-17 读数口径不稳 + 决策登记行内断裂未被行首重数检出；转述引文 ×2 = 判定表 C-5 复算命令双反斜杠 + 判定表 §0 源侧哈希等值断言失效；映射闭合 ×1 = 判定表 §0 钉住值行的跨节指向不成立）；A-17 读数按稳定口径重述为 **45 源文件（排除 `__pycache__` 字节码）**，历史 84 口径保留并标注 | 0.9 | Mavis | 2026-12-24 | null |
| F2K-DEC-018 | progress_ruling | [发现日志](../discoveries/README.md) F2K-DIS-014 ~ F2K-DIS-016 / [PROGRESS](../PROGRESS.md) P-024 ~ P-025 | 把此前**只散见于散文**的 3 项残余诚实边界（本地路径资产的外部可得性 / NASEM·ACM 未并入本仓正文 / 上游「只前向」条款导致存量不追溯）**正式登记为发现并挂待办**：三条均置 `open`，各挂一条 `pending` 待办（P-024 / P-025 / P-015），**不宣称已关闭**；F2K-DIS-013（上游 CONSUMERS 登记）维持 open 并挂 P-023 | 0.9 | Mavis | 2026-12-24 | null |
| F2K-DEC-019 | m7_sample | [M7 证据账本](../M7_EVIDENCE_LOG.md) 样本 16 | 登记源质量分层与交叉验证机制调研轮：4 条发现（4P2：源质量分层缺失 / 交叉验证机制不足 / 决策登记行内断裂第三次复发 / 发现日志新增链接层级错误）与 3 处形态 II 复发（转述引文 ×1 = 判定表 §3 判据面未引源质量维度；计数 ×1 = 决策登记行内断裂复发；映射闭合 ×1 = 新增链接层级错误）；外部锚点 3 组 6 条**原文级直取**（Stanford GSE 斜向阅读 / St Andrews PROMPT / eLife Reviewed Preprint），其余仅摘要级线索一律降级登记、不作判据支撑；分析与提案落 [源质量分层与交叉验证机制](../SOURCE_QUALITY_CROSSVALIDATION.md)，**本仓当前不执行**（落地登记 F2K-DIS-017 / F2K-DIS-018 / P-026） | 0.9 | Mavis | 2026-12-24 | null |
| F2K-DEC-020 | m7_sample | [M7 证据账本](../M7_EVIDENCE_LOG.md) 样本 17 | 登记低密度高噪音源处理机制调研轮：5 条发现（5P2：材料处理轴缺失——去噪/压缩/增量/真伪判别四道闸全无登记面亦无门禁；「不可判定」与「已证伪」在登记面上同形；A-E1 三要素只覆盖本机资产的同一性、未覆盖外部材料抽取过程的可复算性；Q·X 两轴未覆盖材料内部信息密度与材料→断言的转换过程；M7 §4「残余诚实边界 N 条」与判定表 §6.1 实读行数失配——上一轮引入 F2K-DIS-019 后未回写计数）；外部锚点 **10 条原文级直取**（RefinedWeb / FineWeb / FinTruthQA / HALAS / ACL 2025 ACL 1190 / ECTs-100 / ECTSUM 条目页），社区案例 3 条**降级**（taxueseek 研报适配层 / share-price.net Reddit 扫描器 / finfluencer-audit 转述），FINRA 2210 / SEC Reg AC / CFA·NIRI / ECTSUM 论文正文等 9 条**未直取**逐条登记；本地对照仓 `%FIN_AGENT_ROOT%` 全部数字与代码读数标为**转述级**、不作判据支撑；分析与提案落 [低密度高噪音源的有效信息提取](../NOISY_SOURCE_EXTRACTION.md)，**本仓当前不执行**（落地登记 F2K-DIS-019 / P-027）；metadata = {载体: M7 证据账本 §1 样本 17, 发现数: 5（5P2）, 形态II复发: 1 处（计数 ×1）, 外部锚点: 10 条已直取 / 9 条未直取, 本地对照: %FIN_AGENT_ROOT% 全部读数为转述级} | 0.9 | Mavis | 2026-12-24 | null |
| F2K-DEC-021 | m7_sample | [M7 证据账本](../M7_EVIDENCE_LOG.md) 样本 18 | 登记双基座交叉异基座独立审查轮：22 条 P2 发现（会话 A 17 条 + 会话 B 5 条，合并为 15 个问题簇）+ 6 条 P3 观察，作者侧逐条独立复核后**驳回 0 条、部分驳回 1 条**（会话 B F-01 级别判定，处置采纳）、P3 观察全部采纳；23 处形态 II 复发按「每处元断言失配站点计 1 处」口径分桶登记（计数 ×10 / 转述引文 ×4 / 映射闭合 ×9），合计 51 → 74；**发现编号命名空间迁移**：本仓 `DIS-001~020` 迁至 `F2K-DIS-001~020`，与上游 `DIS-` 序列彻底分离（处置见判定表 C-6 偏离登记），历史制品不改写、歧义挂 F2K-DIS-020 / P-028；11 处跨仓链接补 `源项目·` 档位前缀（档 2 计数 9 → 20，全部带前缀）；零改写证明 = 643 行 SHA-256 逐行 diff = 0 | 0.9 | 审查臂 `opencode/deepseek-v4.1-flash-free`（DeepSeek 系）+ `openrouter/z-ai/glm-5`（GLM 系）+ 作者侧 Mavis | 2026-12-24 | null |
| F2K-DEC-022 | m7_sample | [M7 证据账本](../M7_EVIDENCE_LOG.md) 样本 19 | 登记编号别名对照表落档轮：建旧号→新号别名对照表（`DIS-001~020` → `F2K-DIS-001~020`，20 条逐条映射 + 语义差异 + 上游同号条目）；5 件历史审计制品加「编号已迁移」注记（不改历史正文）；F2K-DIS-020 由 open 转 resolved（残余边界 8 → 7 条）；P-028 结案 | 0.9 | Mavis | 2026-12-24 | null |
| F2K-DEC-023 | m7_sample | [M7 证据账本](../M7_EVIDENCE_LOG.md) 样本 21 | P-011 外部锚点取证轮判定：11 项假设升级为 A-22 ~ A-35（H-5 / H-6 / H-15 原表述经原文证伪后按现行实值登记；H-1 按登记备选路径换锚 WikiContradiction / ContraDoc；H-10「2.8k 财报」未证实不升级），5 条留假设区并细化查证路径（H-2 / H-3 / H-7 / H-13 / H-14）；RESEARCH v1.2 + DESIGN v1.5 / IMPLEMENTATION v1.3 / CHECKLIST v1.3 引用同步与性能 6.4 闭合；F2K-DIS-001 转 resolved、P-011 结案 | 0.9 | Mavis | 2026-12-24 | null |
| F2K-DEC-024 | progress_ruling | [源质量提案](../SOURCE_QUALITY_CROSSVALIDATION.md) §8 / [M7 证据账本](../M7_EVIDENCE_LOG.md) 样本 25 | P-026 承载提案「源质量分层与交叉验证机制」评审裁决：**修改后采纳**——Q 轴（Q1–Q5 + PROMPT 五维 + 撤稿与利益冲突规则）与 X 轴（独立性组 + 类型多样性 + 五步仲裁 + 确定性四档 + 引用语境 + 时效监控）作为路线总纲登记面与门禁定义（M10）采纳；三处必改项当场修正（C-6 撞号 → C-7；Q2/A 级门槛口径矛盾 → 统一 Q1–Q3 + Q2 披露标注；M10 补「跨载体类型」条件）；两处建议项（值域封闭词表、四档分档判据）留落地时执行；落地仍 pending（P-026 状态不变） | 0.9 | 用户授权 + 评审臂 Claude（claude-sonnet-5） | 2026-12-25 | null |
| F2K-DEC-025 | progress_ruling | [噪音源提案](../NOISY_SOURCE_EXTRACTION.md) §11 / [M7 证据账本](../M7_EVIDENCE_LOG.md) 样本 25 | P-027 承载提案「低密度高噪音源的有效信息提取」评审裁决：**修改后采纳**——材料处理轴（五闸 G0–G4 / 四层真伪判别 L0–L3 / 四个不可识别标记 / 可压与不可压清单）作为路线总纲登记面与门禁定义（M11）采纳；两处必改项当场修正（C-6 撞号 → C-8；清洗日志值域增「机械探针协议引用」等价形态——存量 E1 取证不误标「未回填」）；两处建议项（8 类期限模式显式清单、近似指纹选型属实现期）留落地时执行；落地仍 pending（P-027 状态不变） | 0.9 | 用户授权 + 评审臂 Claude（claude-sonnet-5） | 2026-12-25 | null |
| F2K-DEC-026 | progress_ruling | [PROGRESS](../PROGRESS.md) P-014 / spec 四文档 | spec 四文档（`spec/finance2kg-knowledge-engineering`）定位 = **本项目路线总纲，不可直接实施**（用户裁决 2026-12-25）：RESEARCH / DESIGN / IMPLEMENTATION / CHECKLIST 为总纲层路线与契约面，任何实现不得按其正文直接施工——即便未来解除「仅设计文档」交付边界（P-014），实施也须先产出实施级细化设计再动工；P-026 / P-027 两提案的落地动作全部为总纲级登记面动作（登记列 / 适配层节 / M7 节 / 判定表登记项 / 门禁 M10·M11 定义），与该定位相容，门禁触发执行属实现期 | 0.9 | 用户裁决 | 2026-12-25 | null |
| F2K-DEC-027 | progress_ruling | [M7 证据账本](../M7_EVIDENCE_LOG.md) 样本 26 / [PROGRESS](../PROGRESS.md) P-026 / P-027 | P-026 / P-027 落地完成（2026-12-25 落地轮）：Q 轴 + X 轴 + 材料处理轴全部落成登记面与门禁定义（适配层 v1.3 + RESEARCH §2.5 逐条登记 32 条回填 + 附录 C 三态分列 + M7 §6 / §7 + M10 / M11 门禁定义 + 判定表 C-7 / C-8；F2K-DIS-017 / 018 / 019 转 resolved）；门禁机械执行属 P-014 实现期；**取代 DEC-024 / DEC-025 中「落地仍 pending」的附属状态陈述**（二者裁决本体不变、正文不改——承本表登记纪律「状态变更走新条目」） | 0.9 | 用户授权 + Mavis | 2026-12-25 | null |
| F2K-DEC-028 | progress_ruling | spec 四文档（总纲写法规范） | 总纲（spec 四文档）是一份**详细的索引**：对落地成果的回写须**简洁概括 + 链接至原始文档**，具体细节（词表、判据、逐条数据、聚合表）一律留在原始登记面文档（适配层 / RESEARCH / M7 / 提案文档），总纲**控制内容膨胀**（用户裁决 2026-12-25）——承 DEC-026「路线总纲」定位的写法细化；本轮据以将 DESIGN §3.9 与 IMPLEMENTATION §2.3 瘦身为索引式 | 0.9 | 用户裁决 | 2026-12-25 | null |
| F2K-DEC-029 | adr | [ADR-0006](../../adr/ADR-0006-git-initialization-and-sanitized-publishing.md) 全文 | 判定表 C-3（无 git 版本控制）经用户裁决落地：真值仓 git 化（main、`.gitattributes` 字节精确 `* -text`、单一快照不伪造逐轮历史、提交门禁 = 三校验器）+ 双仓脱敏发布（真值仓含真实本机路径永不外推；发布仓 = `scripts/sanitizer.py` 机械脱敏投影，9 条路径映射 / 排除清单 5 件 / 白名单 4 条显式登记，投影后敏感残留零命中门禁），对 GitHub 唯一出口；C-3 转「已裁决并执行」、J-1 入库面成立、J-2 双仓口径、新增 C-9；P-023 非-git 前置消失 | 0.9 | 用户裁决 | 2026-12-26 | null |
| F2K-DEC-030 | progress_ruling | [ADR-0007](../../adr/ADR-0007-unlock-implementation-and-b0-start.md) 全文 / PROGRESS P-014 / [批次规划](../IMPLEMENTATION_BATCH_PLAN.md) §0·§5 / [B0 细化设计](../B0_DETAIL_DESIGN.md) | 用户解除「仅设计文档」交付边界（2026-12-28）：P-014 转 in-progress、B0 实施启动批开工；ADR-0003 交付形态条款被 ADR-0007 取代（验收裁剪逻辑对未完成项延续）；DEC-026 前置生效——施工依据 = 实施级细化设计（docs/B0_DETAIL_DESIGN.md），不得按 DESIGN 正文直接施工；B0 门禁不降级（未达标延期） | 0.9 | 用户裁决 | 2026-12-28 | null |

## 2. 决策类型词表

本仓使用四类 category（上游三类 + 本仓一类）：

| category | 语义 | 载体 |
|----------|------|------|
| adr | 架构决策 | `adr/ADR-000N-*.md` |
| progress_ruling | 待办裁决 | `docs/PROGRESS.md` |
| m7_sample | 核验样本 | `docs/M7_EVIDENCE_LOG.md` §1 |
| compliance_deviation | 上游符合性偏离登记 | `docs/COMPLIANCE_TABLE.md` |

## 3. 关系类型

承上游 §2.4 的关系映射，本仓实际使用：

| 关系 | 本仓实例 |
|------|---------|
| CAUSED | ADR-0002 ← ADR-0001（因定位决策才有断言落地问题）；ADR-0004 ← ADR-0002 |
| INFLUENCED | ADR-0001（上游 ADR-0006 决策 5 的"判定权拆分"）→ ADR-0005 的 Adopt/Adapter 取舍 |
| PRECEDENT_FOR | M7 样本 6（元断言逃逸实例）→ RESEARCH 的"主动降级而非留正文"取舍 |
| INFLUENCED | M7 样本 9（异基座独立审查轮）→ ADR 的 `id` 改号执行、SPEC_PROCESS §5 登记表重写、判定表分列判定 |
| INFLUENCED | M7 样本 10（外部锚点取证 + 跨节计数对账轮）→ 判定表 C-5 按层 A / B / C 重写、CHECKLIST §8 A-9 与判定表 §3 / §4 计数修正、CODE_WIKI 与 evidence.svg 派生视图级联 |
| INFLUENCED | M7 样本 11（只读预审轮）→ 裁决包按上游 ADR-0009 网关与 ADR-0006 附录 A 成形、发现日志映射闭合修正（F2K-DIS-004 / F2K-DIS-005）、上游 CONSUMERS 登记请求提出（F2K-DIS-013） |
| INFLUENCED | M7 样本 12（P2 修正 + 只读预审复跑轮）→ 裁决包 §5.1 等价读数面与 §6.1 裁断两问证据对照、发现日志 F2K-DIS-013 备注补记、判定表 §1 的 J-1 / J-2 / J-4 判据行改写为人工口径变体、CODE_WIKI 与 evidence.svg 派生视图级联 |
| INFLUENCED | M7 样本 16（源质量与交叉验证调研轮）→ 源质量分层与交叉验证机制分析文档落盘、2 项设计缺口登记为 F2K-DIS-017 / F2K-DIS-018 并挂 P-026、CODE_WIKI §2.1 树与 §1 导航与 §9 索引补登、判定表 §3 与 §6.1 增指针与登记行 |
| INFLUENCED | M7 样本 17（低密度高噪音源处理机制调研轮）→ 低密度高噪音源的有效信息提取分析文档落盘（§5 五闸处理链 + §6 四层真伪判别 + §7 可压/不可压清单）、1 项设计缺口登记为 F2K-DIS-019 并挂 P-027、CODE_WIKI §1 导航与 §2.1 树与 §9 索引补登、判定表 §3 判据行增材料处理轴指针与 §6.1 增登记行、PROGRESS §2 三域视图与 §3 执行顺序与 §4 诚实边界、evidence.svg 按机械真值回写 |
| INFLUENCED | M7 样本 18（双基座交叉独立审查轮）→ 11 处跨仓链接补 `源项目·` 档位前缀、发现编号命名空间迁至 `F2K-DIS-` 前缀（判定表 C-6 偏离登记）、判定表 §2 / §4 / §5 / §6 读数修正与 C-6 新增偏离行、CODE_WIKI §1 导航与 §2.1 树与 §6 门禁声明与 §9 索引与 §10 stats 级联、evidence.svg 按机械真值回写、DEV-LOG-003 开发日志落盘 |
| INFLUENCED | M7 样本 19（编号别名对照表落档轮）→ 发现日志新增「编号别名对照表」节（20 条）、5 件历史审计制品加「编号已迁移」注记、F2K-DIS-020 结案（残余边界 8 → 7 条）、判定表 §6.1 与 M7 §4 同步、CODE_WIKI §6 / §10 与 evidence.svg 按机械真值回写 |
| INFLUENCED | M7 样本 15（残余边界登记轮）→ 3 项残余诚实边界登记为 F2K-DIS-014 ~ F2K-DIS-016 + 待办 P-024 / P-025、判定表 §7 增残余边界登记节、CODE_WIKI §6 / §10 与 evidence.svg 按机械真值回写 |
| INFLUENCED | M7 样本 14（裁定落地轮）→ RESEARCH §2.4 三要素登记与 A-17 读数稳定口径重述、判定表 C-5 结论列改写、判定表 §0 上游变更登记、CODE_WIKI 与 evidence.svg 与判定表 §4 / §5 按机械真值回写、上游新基线（594 文件） |
| INFLUENCED | M7 样本 13（派生视图级联 + 终验轮）→ 判定表 §6 标题区间修正为 C-1 ~ C-5、CODE_WIKI §6 / §10 与 evidence.svg 与判定表 §4 / §5 按机械真值回写、M7 分桶表新增 evidence.svg 载体行与「级联与终验同批」纪律 |
| INFLUENCED | M7 样本 25（提案评审轮）→ 两份提案文档各增「评审结论」节（DEC-024 / DEC-025）、判定表落点编号修正（C-7 / C-8）、决策登记 DEC-024 ~ DEC-026、PROGRESS P-014 / P-026 / P-027 注记、discoveries F2K-DIS-017 ~ 019 注记、CODE_WIKI §9 索引同步 |

## 4. 登记纪律

1. 决策一经登记**不改历史正文**；状态变更走新条目 + `valid_until`。
2. `confidence` 沿用上游口径固定 0.9 占位，除非有 E1 / E2 级证据支撑更精确的值。
3. 每条决策须可定位到载体文件与其章节。
4. 决策与断言**不重复登记**：决策讲"裁了什么"，断言讲"事实有多硬"。