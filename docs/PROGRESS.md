# PROGRESS · 待办与任务状态

---

id: F2K-PROGRESS
type: framework
version: 1.26
status: active
date: 2026-12-25
depends: [F2K-SPEC-PROCESS]
upstream: null
---

> **状态词表**（承上游 DC2.1，轴正交于文档状态）：`done`（机器可派生）/ `in-progress`（机器可派生）/ `pending`（人工裁决）/ `blocked`（人工裁决）。
> **位点单来源**：本表状态列是**唯一人工位点**；`done` / `in-progress` 的真值源为「事件流 step 序表 ∪ feature 四文档 front-matter」，本仓尚无事件流，故由四文档齐备派生。
> **禁止双写**：同一任务态不得同时由机器与人工生成。
> **附注形态登记**（2026-12-28 第三轮审查 F-04 检出后显式登记）：`done` 状态允许在状态列附带括注文本（时点与交付说明——P-012 / P-013 / P-026 / P-027 / P-032 ~ P-039 共 11 行）；**主 token 仍为四值之一**，附注不改变任务态判定，词表取值按主 token 判定。

---

## 1. 任务表

| ID | 事项 | 依据 | 验收标准 | 状态 |
|----|------|------|---------|------|
| P-001 | 仓治理改造：建同构 Spec 结构并接入上游三校验器 | 用户指令「本框架需要遵守上述规范」 | 三校验器可运行且零 P1/P2 违规 | done |
| P-002 | RESEARCH 改造为 A/B/C 断言分级 + T1–T4 来源分层 + §0 统计表 | [F2K-ASSERTION](./ASSERTION_EVIDENCE_FRAMEWORK.md) | R7 声明计数 = 机械重数 | done |
| P-003 | DESIGN 补 DC1 七字段 front-matter + 「基于调研」行 + 命名空间登记 | 上游 PLAN §1 DC1/DC4/DC5 | M2 零违规；M6 版本引用一致 | done |
| P-004 | IMPLEMENTATION 产出，含 DC6 五节外部复用证据 | 上游 PLAN §1 DC6 | 五节齐备 + 决策词表命中 | done |
| P-005 | CHECKLIST 产出，含 §10.1 八类验收统计 | 上游 CHECKLIST 模板 | 算术自洽且 = 机械重数 | done |
| P-006 | 建立 M7 证据账本（样本表 + 分桶表 + hits 块） | 上游 M7_HITS_DESIGN §4 | m7_stats 零违规 | done |
| P-007 | 建立派生视图：CODE_WIKI 索引 + stats 机读块 | 上游 repo-stats DESIGN §4 | repo_stats 零 P1/P2 | done |
| P-008 | 产出 ADR 与决策记录登记 | [F2K-DECISION-RECORD](./DECISION_RECORD_CONTRACT.md) | 每份 ADR 含十字段映射 | done |
| P-009 | 建立上游符合性判定表 | 上游 ADR-0006 决策 5 | 三列格式 + 逐项读数 | done |
| P-010 | 终验：三校验器 + 全覆盖终验 grep（不抽样） | 上游 SPEC_PROCESS §7 修改纪律 | 全绿 + 残余为零 | done |
| P-011 | 外部锚点原文级取证升级（剩余 ◐ 级） | [RESEARCH](../spec/finance2kg-knowledge-engineering/RESEARCH.md) 附录 C | **done（2026-12-24 取证轮）**：11 项假设升级（产出 A-22 ~ A-35 共 14 条；H-5 / H-6 / H-15 原表述经原文证伪后按现行实值登记；H-10「2.8k 财报」未证实不升级；H-1 按登记备选路径换锚 WikiContradiction / ContraDoc），5 条留假设区并细化查证路径（H-2 / H-3 / H-7 / H-13 / H-14）；全部新引文经 curl + `grep -F` 机械逐字复验 | done |
| P-012 | FIBO / FIRE 与本仓本体的对齐映射表落地 | [DESIGN](../spec/finance2kg-knowledge-engineering/DESIGN.md) §2.2 | 映射表可机械核验 | done（2026-12-25 取证轮：FIBO 域级 25 类目 M-01~M-25（状态词表封闭三值）+ FIRE 类型级 E-01~E-13 实体 / X-01~X-18 关系（依官方仓 `fire_types.json` 机读拼写）+ 机械核验协议四检查 4/4 PASS（Python，与本仓 dc_validator / m7_stats / repo_stats 同运行时）；§10.7 P012-01~05 已落实；三校验器 0 违规） |
| P-013 | 口径表达式 DSL 的基准算例（golden vector）落地 | [DESIGN](../spec/finance2kg-knowledge-engineering/DESIGN.md) §2.8 | 每个口径附输入 + 期望输出 | done（2026-12-25 取证轮：DESIGN v1.7 §2.8 新增基准向量集 GV-01~GV-12——自包含输入（显式序列或 MINSTD-LCG 确定性生成协议）+ 实算期望值（三断言面：长度 / null 计数 / 末端值，小向量附逐点序列）；机械核验协议（纯标准库 Python，与本仓校验器同运行时）实测 12/12 PASS；三处求值语义补全性裁决（std ddof=1 / winsorize 分位阈值随口径版本发布 / 零方差输出 null）；§10.8 P013-01~05 已落实） |
| P-014 | Step 9 实现阶段（B0 实施启动） | [SPEC_PROCESS §0](../SPEC_PROCESS.md) / [DEC-026](./decisions/DECISION_REGISTRY.md) / [ADR-0007](../adr/ADR-0007-unlock-implementation-and-b0-start.md) | 用户已解除「仅设计文档」交付边界（2026-12-28，ADR-0007）；施工依据 = 实施级细化设计（[B0_DETAIL_DESIGN](./B0_DETAIL_DESIGN.md)——DEC-026 前置），不得按 DESIGN 正文直接施工；B0 退出门禁 = 批次规划 B0 行（空图谱可发布 / G0–G2 与 G1-PIT 可运行 / manifest + checksum 校验 / as_of 与 vintage 贯通）；未达标延期不降阈 | in-progress（2026-12-28 解除轮：B0 实施启动批开工，细化设计已产出；B0 门禁验收待施工完成）→ **done（2026-12-28 B0 收官轮，M7 样本 51）**：B0 四件全落位（B0-T01 records schema + 源注册表 + 测试首件 / B0-T02 规则集三件 + 四版本线骨架 + manifest schema / B0-T03 门禁骨架 gates.json + gatekeeper.py + G1-PIT 四检查 + 两不变式 / B0-T04 测试补全 + CI 接入 + 空图谱首发）——全部 A 站子代理产出、主控 sha256 逐字节终验；**B0 退出门禁四项主控全过**（verify-manifest 9 件零失配 exit 0 / gatekeeper run 空数据全过 exit 0 / unittest discover 64 测试 OK 含 as_of 与 vintage 贯通 / manifest + checksum 校验通过）；**M-0 达成**（release 0.1.0-empty 首发赋值 + 九件自包含快照 + manifest 真门禁读数 + checksum 锚） |
| P-015 | 上游版本漂移季度复核（回流通道） | [COMPLIANCE_TABLE](./COMPLIANCE_TABLE.md) | 每次复核留 M7 样本行 | pending |
| P-016 | 异基座独立审查轮（补 RULE-4 / RULE-5 证据缺口） | [SPEC_PROCESS](../SPEC_PROCESS.md) §6 RULE-4 / RULE-5 | 独立会话只读执行 A1–A10；审查前后全仓 SHA-256 比对 diff = 0；发现逐条进 M7 样本 9 | done |
| P-017 | 异基座审查发现的处置（2P1 + 15P2 + 5P3） | [审查报告](./audit/INDEPENDENT_PASS_20261223_REPORT.md) | 17 条发现逐条复核处置；命中声明项同步回写（M7 hits / CODE_WIKI §6+§10 / CHECKLIST §10.1 / 判定表） | done |
| P-018 | A 类断言的「本机可复算（A-E1）」变体是否被上游接受（偏离 C-5） | [COMPLIANCE_TABLE](./COMPLIANCE_TABLE.md) C-5 | **上游侧已裁定**：2026-12-24 上游 ADR-0012 v1.1 `accepted`（受理批 P-190）——Q1 是（A 类增列 A-E1 本机可复算变体，**A 标签与 A 计数口径不变**）／Q2 成立子形态、**以三要素为界**（缺内容锚不得标 E1）／Q3 是（`url` / `quote` 可 null = 上游框架内 B 类依赖源位）；ADR-0006 附录 A 入表 RF-002（计入 = 是，窗口 W2）。**本仓侧已按三要素收敛**：5 条本机断言逐条补齐复算协议 / 固定环境 / 内容锚（见 [RESEARCH](../spec/finance2kg-knowledge-engineering/RESEARCH.md) §2.4），判据与等级标签均未改动 | done |
| P-019 | C-5 三层偏离收敛：层 B（可重放性口径）单方写实登记 + 外部锚点取证轮 | [COMPLIANCE_TABLE](./COMPLIANCE_TABLE.md) C-5 / [M7 证据账本](./M7_EVIDENCE_LOG.md) 样本 10 | 判定表 C-5 按层 A / B / C 重写；M7 样本 10 登记且 hits 块由 `m7_stats.py --write` 重生成；派生视图（CODE_WIKI §6 + §10 / CHECKLIST §9 / 判定表 §5 / evidence.svg）级联同步；三校验器零违规；上游 592 文件 SHA-256 零差异 | done |
| P-020 | P-018 上游裁决包成形 + 只读预审（上游受理格式核对 / 判据事实核对 / 跨节计数对账） | [裁决包](./audit/P018_UPSTREAM_ADJUDICATION_PACKAGE.md) / [预审报告](./audit/P018_UPSTREAM_ADJUDICATION_PREREVIEW.md) | 裁决包按上游 ADR-0009 网关与 ADR-0006 附录 A 字段成形；只读预审通过（2 项 P2 属提交时同步处置项、3 项 P3 需盯办）；上游 CONSUMERS 未登记本仓（F2K-DIS-013）；映射闭合失配 2 处已修正；上游两仓 592 文件 SHA-256 零差异 | done |
| P-021 | 裁决包预审 P2 修正（PR-1 等价读数面 / PR-2 裁断两问证据对照）+ PR-4 源侧锚规则改写 + 只读预审复跑（不写上游） | [裁决包](./audit/P018_UPSTREAM_ADJUDICATION_PACKAGE.md) §5.1 / §6.1 / [预审报告](./audit/P018_UPSTREAM_ADJUDICATION_PREREVIEW.md) | 裁决包 §5.1 给出本仓侧 J-1~J-4 等价读数面（J-1 指针 3 份实枚举 + 落盘 `Test-Path` + SHA-256 基线；J-3 4/4 一致；J-2 / J-4 **不主张满足**）、§6.1 给出裁断两问的证据对照、源侧锚改为「提交瞬间由上游复算 SHA-256」；只读预审复跑（上游版本行再实读 + 上游只读检查器再实跑 + `upstream:` 指针实枚举 + 跨节计数对账）通过；上游 592 文件 SHA-256 mismatch = 0；M7 样本 12 登记（5 条发现 3P2 + 2P3、1 处形态 II 复发）+ 样本 13 登记级联与终验轮（17 条发现 17P2、17 处形态 II 复发：派生视图欠账 16 处 + 判定表 §6 标题区间失配 1 处）；派生视图级联（含判定表 §6 标题改为 C-1 ~ C-5）+ 三校验器零违规 | done |
| P-022 | 上游 ADR-0012 裁定落地：A-E1 三要素补齐 + 上游变更登记与重新基线 + 全链级联 + 终验 | [RESEARCH](../spec/finance2kg-knowledge-engineering/RESEARCH.md) §2.4 / [裁决包](./audit/P018_UPSTREAM_ADJUDICATION_PACKAGE.md) / [新基线](./audit/UPSTREAM_BASELINE_20261224.sha256) | 5 条本机断言逐条补齐三要素（内容锚 = 版本库 commit 或内容 SHA-256 清单哈希）；上游仓变更按「上游变更登记」记账并出**新基线**（上游两仓 594 文件）；判定表 C-5 / 适配层 / 宪法 / M7 样本 14 / 决策登记 / 派生视图（CODE_WIKI §2.1·§6·§9·§10 + evidence.svg + 判定表 §4·§5）全链级联；三校验器零违规 + 跨节计数对账全绿 + 上游 594 文件 SHA-256 mismatch = 0 | done |
| P-023 | 上游 CONSUMERS 登记本仓（上游已受理转 Layer-1 待办） | [裁决包](./audit/P018_UPSTREAM_ADJUDICATION_PACKAGE.md) R1 / [发现日志](./discoveries/README.md) F2K-DIS-013 | 上游 `scripts/downstream_compliance.py` 的 `CONSUMERS` 收录 `finance2kg`；**前置更新（2026-12-26）**：本仓已 git 化（[ADR-0006](../adr/ADR-0006-git-initialization-and-sanitized-publishing.md)）——「非 git 仓人工口径变体」需求消失，J-1~J-4 可按标准 git 口径请求登记（git 化前等价读数面仍留痕裁决包 §5.1）；登记后上游 CONSUMERS 条目数由 1 增至 2 且与本仓读数逐项对照 | pending |
| P-024 | A-E1 内容锚的**外部可得性**补强：为 A-17 / A-18 / A-20 / A-21 的本机资产提供外部可获取的内容锚（版本化归档 DOI / SWHID / 权威发布通道 / 可验证公开镜像） | [发现日志](./discoveries/README.md) F2K-DIS-014 / [RESEARCH](../spec/finance2kg-knowledge-engineering/RESEARCH.md) §2.4 | 4 条本机断言各自具备**外部可获取**的内容锚（第三方可按锚取回资产本体）；达成前，本仓在判定表 C-5 与 RESEARCH §2.4 持续标注「同一性 ≠ 可得性」，**不得宣称第三方可原样重放** | pending |
| P-025 | NASEM 2019 与 ACM Artifact Review and Badging 原文**并入本仓判据释义**（须同批评审 A / H 计数口径） | [发现日志](./discoveries/README.md) F2K-DIS-015 / [RESEARCH](../spec/finance2kg-knowledge-engineering/RESEARCH.md) 附录 C | 两条原文引文进本仓判据释义面；A 类断言计数、H 类假设区计数与 `dc_validator` M4 口径同步更新（计数变化须由 M4 复算而非手改）；并入后本仓判据释义**不再依赖上游转引** | pending |
| P-026 | **源质量分层（Q 轴）与主张级交叉验证（X 轴）落地** | [发现日志](./discoveries/README.md) F2K-DIS-017 / F2K-DIS-018 / [分析与提案](./SOURCE_QUALITY_CROSSVALIDATION.md) §3–§5 | 适配层 §2 增「独立性组 / 类型多样性 / 冲突仲裁 / 证据确定性」四节、§3 增「Q1–Q5 + PROMPT 五维」表；RESEARCH §2 每条外部断言增 `T` / `Q` / `独立性组` 三列（同步 M4 口径）；M7 增 §6 交叉验证矩阵并新增门禁分支 M10（独立组 ≥2、≥1 个 Q1、**跨载体类型**、无 Q5 单源、冲突未静默）；**次序**：先登记列后门禁，并先做存量回填（参照上游 P-173「存量不追溯」先例）。**提案已评审：修改后采纳（2026-12-25，DEC-024 / M7 样本 25），必改项已当场修正** | done（2026-12-25 落地轮，M7 样本 26）：适配层 §2.1–2.4 / §3 生效词表（Q1–Q5 + PROMPT 五维 + 独立性组 / 类型多样性 / 五步仲裁 / 确定性四档）；RESEARCH §2.5 逐条登记表（32 条外部断言回填 Q / 独立性组，无「存量未回填」残留）；M7 §6 交叉验证矩阵 + M10 门禁定义（五条件，对新增断言生效、存量不追溯）；判定表 C-7 登记；M10 机械执行属 P-014 实现期 |
| P-027 | **低密度高噪音源的处理机制落地**（去噪 / 压缩 / 增量 / 真伪判别四道闸 + 「不可判定」登记面） | [发现日志](./discoveries/README.md) F2K-DIS-019 / [分析与提案](./NOISY_SOURCE_EXTRACTION.md) §5–§8 | 适配层增「材料处理轴」小节；RESEARCH §2 每条**外部** A 类行增 `载体类型` / `清洗日志` / `增量四态` / `span 锚` 四列（同步 M4 口径；`清洗日志` 值域含「机械探针协议引用」等价形态——存量 E1 取证不误标「未回填」）；RESEARCH 附录 C 假设区**分列**「不可判定」与「已证伪」；M7 增 §6 材料处理登记并新增门禁分支 M11（载体缺失 / 无清洗日志 / 未标增量态 / 带不可识别标记却下真伪结论 ⇒ 违规）；**次序**：先登记列后门禁，并先做存量回填（存量条目先标「存量未回填」，参照上游 P-173「存量不追溯」先例）。**提案已评审：修改后采纳（2026-12-25，DEC-025 / M7 样本 25），必改项已当场修正** | done（2026-12-25 落地轮，M7 样本 26）：适配层 §3.1 材料处理轴生效词表（五闸 / 四层判别 / 四个不可识别标记 / 可压不可压清单）；RESEARCH §2.5 四列回填（载体类型 / 清洗日志 / 增量四态 / span 锚——清洗日志值域含「机械探针协议引用」等价形态）+ 附录 C 状态三态分列（待查证 / 不可判定 / 已证伪——修复「不可判定与已证伪同形」）；M7 §7 材料处理登记 + M11 门禁定义；判定表 C-8 登记；M11 机械执行属 P-014 实现期 |
| P-028 | 发现编号**别名对照表**建立（编号迁移后的跨仓解析消歧） | [发现日志](./discoveries/README.md) F2K-DIS-020 / [R2 报告](./audit/INDEPENDENT_PASS_20261224_R2_REPORT.md) | 在发现日志或独立登记面建立**旧号 → 新号**别名对照表（`DIS-001~020` → `F2K-DIS-001~020`，逐条列映射与语义差异）；历史审计制品加「编号已迁移」注记（不改历史正文）；此后新增制品一律用 `F2K-DIS-` 号；跨仓检索按对照表判读 | done |
| P-029 | **多形态独立审查的周期化**（把 R2 双基座与 AUDIT-T01 A 站子代理审计固化为回流期固定动作） | [R2 报告](./audit/INDEPENDENT_PASS_20261224_R2_REPORT.md) §1 / [AUDIT-T01 任务卡](../agent-cards/AUDIT-T01.md) / [A 站审计报告](../agent-audit/report.md)（2026-12-28 先例，M7 样本 47） | 每次季度回流（P-015）至少含**三个形态**：① 与上一轮不同基座的独立审查会话 + ② 同基座会话（保跨轮可比，两会话互不可见）+ ③ **A 站子代理机械审计**（RPC agent-cli 正式派发通道——[AUDIT-T01 任务卡](../agent-cards/AUDIT-T01.md) 为模板：14 项机械核验 / 只读纪律 / accept 命令化 / 一次派发零返工；台账 ledger + 证据 9 件 + content_digest sha256 自动留痕 = 零改写证明机制自带，替代人工 SHA-256 基线证明）；每轮出任务书 / 原始输出 / 报告三件套 | pending |
| P-030 | **第二轮异基座独立审查轮（双基座交叉）执行** | [R2 报告](./audit/INDEPENDENT_PASS_20261224_R2_REPORT.md) / [任务书](./audit/INDEPENDENT_PASS_20261224_R2_TASK.md) | 两个独立会话互不可见地执行 A1–A12（会话 A = `opencode/deepseek-v4.1-flash-free`，与第一轮同基座 ⇒ 跨轮可比；会话 B = `openrouter/z-ai/glm-5`，独立基座 ⇒ 跨基座交叉）；审查前后全仓 643 行 SHA-256 逐行比对 **diff = 0**；双会话原始输出归档 R2 RAW；作者侧交叉比对落 R2 REPORT | done |
| P-031 | **第二轮审查发现的处置**（22 条 P2 + 6 条 P3 观察） | [R2 报告](./audit/INDEPENDENT_PASS_20261224_R2_REPORT.md) §4 | 22 条 P2 逐条复核（驳回 0 / 部分驳回 1 / P3 观察 6 条全部采纳）；11 处跨仓链接补 `源项目·` 档位前缀（档 2 计数 9 → 20）；判定表 5 处读数修正 + **C-6 偏离登记**；发现编号全序列迁至 `F2K-DIS-001~020`（全链 115 处）；M7 样本 18 登记（形态 II 23 处，合计 51 → 74）；派生视图级联；三校验器 0 违规 + 跨节对账 70/70（当轮口径；后续扩项至 80 项）+ 上游 594 文件 mismatch = 0 | done |
| P-032 | **威胁模型专项调研**（BS-05：提示注入 / 数据外泄 / 内容信任分级的外部锚点取证） | [RESEARCH](../spec/finance2kg-knowledge-engineering/RESEARCH.md) §3.2 BS-05 / [发现日志](./discoveries/README.md) F2K-DIS-021 | 外部锚点原文级直取（提示注入攻防族 SecAlign / StruQ / WebInject / WARD——现仅本地对照仓转述级；数据外泄防护与内容信任分级标准）；现状盘点（DESIGN V1.1-11 落点 vs 外部实践）；按需产出提案并走评审链（先例：样本 16 / 17 调研轮）；三校验器全绿 | done（2026-12-25 调研轮，M7 样本 32：A-38 ~ A-43 六条原文级直取——攻防族 SecAlign / StruQ / WebInject / WARD 四篇 arXiv + OWASP LLM01 / LLM02 标准页——curl + grep -F 机械逐字复验 12/12 段；现状盘点 = DESIGN §6.7 五威胁 × T0/T1/T2 信任分级与外部实践一致、通道分离路线获 StruQ 直接对标、无缺口 ⇒ 无需提案；C-6 判据闭合、F2K-DIS-021 转 resolved；NIST AI 600-1 不可直取登记为未直取项） |
| P-033 | **口径建模外部契约专项调研**（DA-3：BQL / dbt 指标契约取证，支撑强度「弱」→ 升级或显式降级） | [RESEARCH](../spec/finance2kg-knowledge-engineering/RESEARCH.md) §3.3 DA-3 / [发现日志](./discoveries/README.md) F2K-DIS-022 | BQL（Bloomberg Query Language）与 dbt 指标契约（Semantic Layer / MetricFlow）原文级取证；DA-3 支撑强度按取证结果升级或降级并同步 RESEARCH §3.3；「口径独立建模 vs 复用外部指标契约」的设计取舍给出外部对标结论 | done（2026-12-25 调研轮，M7 样本 33：A-44 MetricFlow 官方 README + A-45 dbt 指标契约属性参考原文级直取——curl 经 GitHub API raw + 引文 grep -F 机械逐字复验 4/4；DA-3 支撑强度「弱」→「中」并同步 RESEARCH §3.3；C-2 判据闭合（开源侧证实「商业指标定义以表达式承载」）；BQL 官方载体不可公开直取，登记为未直取项；现状盘点 = concept / metric_spec 分离与 MetricFlow 契约结构同构，设计取舍有外部对标、无需提案） |
| P-034 | **低优先级调研合并轮**（BS-13 / BS-14 / BS-16：CI 测试策略 / 知识再分发 IP 边界 / API 消费者契约的外部锚点取证） | [RESEARCH](../spec/finance2kg-knowledge-engineering/RESEARCH.md) §3.2 BS-13 / BS-14 / BS-16 / [发现日志](./discoveries/README.md) F2K-DIS-023 | 外部锚点原文级直取（CI 门禁与 tests/ 布局工程实践对标；知识再分发 IP 条款先例——License / publish_rights 维度；API 消费者契约与弃用政策先例——版本解耦 / deprecation policy）；现状盘点（DESIGN V1.1-14 / V1.1-15 / V1.1-17 落点 vs 外部实践）；按需产出提案并走评审链（先例：样本 16 / 17 调研轮）；三校验器全绿 | done（2026-12-25 合并调研轮，M7 样本 34：A-46 GitHub Actions CI 官方文档 / A-47 Creative Commons BY-SA 4.0 ShareAlike 条款 / A-48 SemVer 2.0.0 规范 / A-49 Kubernetes 弃用政策四条原文级直取 + 引文 grep -F 机械复验；现状盘点 = V1.1-14 CI 门禁、V1.1-15 publish_rights 派生继承约束、V1.1-17 API 解耦与破坏性变更控制三面均有外部对标、无缺口 ⇒ 无需提案） |
| P-035 | **D9 Point-in-Time 纪律专项调研**（金融域 PIT 权威锚点取证，DA-9 支撑强度「弱」→ 升级或显式降级） | [RESEARCH](../spec/finance2kg-knowledge-engineering/RESEARCH.md) §3.3 DA-9 / [发现日志](./discoveries/README.md) F2K-DIS-024 | 金融域 PIT 权威锚点原文级直取（候选：金融数据 as-of / vintage 语义的权威方法论文献、评级机构 PIT 数据方法论、回测前视偏差权威文献——A-30 RelBench leakage 论述仅为邻近锚点）；DA-9 支撑强度按取证结果升级或降级并同步 RESEARCH §3.3；现状盘点（DESIGN §3.8 Point-in-Time 纪律章 + G1-PIT 门禁 vs 外部实践）；按需产出提案并走评审链；三校验器全绿 | done（2026-12-26 调研轮，M7 样本 37：A-50 Kalkbrener & Packham PIT / TTC 评级哲学正式化 + A-51 WFA purge gaps 信息泄漏协议 + A-52 回测不可决情形处理三条原文级直取——curl + grep -F 机械逐字复验 6/6；DA-9 支撑强度「弱」→「中」并同步 RESEARCH §3.3；现状盘点 = §3.8 + G1-PIT 与外部实践一致且有余（学术协议升级为数据门禁）、无缺口 ⇒ 无需提案；金融数据基础设施 PIT 方法论（Moody's / CRSP / IMF）官方载体不可公开直取，登记为未直取项） |
| P-036 | **D10 证据综合层专项调研**（元分析 / publication bias 外部规范取证，DA-10 支撑强度「弱」→ 升级或显式降级） | [RESEARCH](../spec/finance2kg-knowledge-engineering/RESEARCH.md) §3.3 DA-10 / [发现日志](./discoveries/README.md) F2K-DIS-025 | 元分析与 publication bias 外部规范原文级直取（候选：医学元分析报告标准 PRISMA 2020 声明、Cochrane 手册、发表偏倚检测方法文献（漏斗图 / Egger 检验）、null result 的证据学锚点）；DA-10 支撑强度按取证结果升级或降级并同步 RESEARCH §3.3；现状盘点（DESIGN §2.7 claim family / null result / 族级证据等级 vs 外部实践）；按需产出提案并走评审链；三校验器全绿 | done（2026-12-26 调研轮，M7 样本 38：A-53 PRISMA 2020 报告规范 + A-54 Cochrane 13 章非发表偏倚定义与 funnel plot 检验边界 + A-55 Cochrane 15 章 GRADE 证据确信度分级三条原文级直取——curl + grep -F 机械逐字复验 6/6；DA-10 支撑强度「弱」→「中」并同步 RESEARCH §3.3；现状盘点 = DESIGN §2.7 claim family / null result / 族级证据等级与外部方法学一致且有余（人工方法学机制化为数据模型一等公民 + 校验门禁）、无缺口 ⇒ 无需提案；PROSPERO 预注册平台（React SPA 壳）与 GRADE 工作组官网不可静态直取，登记为未直取项） |
| P-037 | **假设区清剿 + DA-11 自证合并轮**（调研留白收敛：H2 / H3 / H13 / H14 四条假设查证 + D11 查询三分类外部对标或自拟自证） | [RESEARCH](../spec/finance2kg-knowledge-engineering/RESEARCH.md) §3.3 DA-11 / 附录 C H2 / H3 / H13 / H14 条目 | 假设区四条逐一查证：H2（BIRD-Interact arXiv 2510.05318 / BEAVER arXiv 2409.02038 论文结果表逐名次摘录，名次须带官方 verified 标志注记）；H3（KGsEval 检索复查 ACL Anthology / Semantic Scholar，或确认系历史转述失真并移出断言面）；H13（ODCS spec schema 段与 OpenMetadata 数据模型字段清单原文级直取 + canonical 六类记录逐字段映射，取证与映射同步）；H14（九维标签外部金融标签标准检索：DAML 库 / IEEE 标准目录 / LSEG 等供应商公开分类学文档，或确认无外部标准、维持自拟自证）；DA-11（Q1 纯数据 / Q2 口径 / Q3 证据结论三分类）外部对标（KGQA 查询分类学 / RAG 检索分层先例）或自拟自证完备性论证；按查证结果逐条升级 A 级（H → A）或转「不可判定 / 已证伪」（状态三态词表）；现状盘点 + 按需提案走评审链；三校验器全绿 | done（2026-12-27 调研轮，M7 样本 41：A-56 Bird-Interact UNA 成绩 + A-57 BEAVER SOTA 成绩 + A-58 ODCS 契约字段级示例 + A-59 OpenMetadata 实体面 + A-60 KQA Pro 查询类型学与 qualifier knowledge + A-61 W3C SKOS 六条原文级直取——curl + grep -F 机械逐字复验 11/11；H2 / H13 / H14 升级闭合退出假设区（收缩 5 → 2，余 H3 待查证 + H7 实施期）；DA-11 支撑强度「无」→「中」（Q2 口径 ↔ KQA Pro qualifier knowledge 同构、Q3 证据综合为治理扩展自证）；C-3 / C-4 判断 rationale 补查证结论；GICS / ISO 3166 / ISO 639 / Semantic Scholar API 不可静态直取，登记为未直取项） |
| P-038 | **总体任务批次规划**（总纲 DESIGN §9.5 P0~P5 路线向实施批次的具体化） | [批次规划](./IMPLEMENTATION_BATCH_PLAN.md) / [DESIGN](../spec/finance2kg-knowledge-engineering/DESIGN.md) §9.5 | 产出 docs/IMPLEMENTATION_BATCH_PLAN.md：B0~B6 七批拆解（B0 实施启动批含 P-014 解锁前置、B1 / B2 = P1 学术线拆分、B3 口径线、B4 消歧融合（双前置 B2 + B3）、B5 迭代版本、B6 质量交付）+ 每批任务面 / 依赖序 / 门禁准入（真值源单点于 DESIGN §9.5）+ 里程碑 M-0 ~ M-6（M-2 = H7 闭合点：gold set v1 校准 §8.1 阈值）+ 与治理待办衔接；索引式写法（DEC-028）；实施启动前置链 = 本规划 → P-014 解锁（用户裁决）→ SPEC_PROCESS Step 9 转适用 → B0 | done |
| P-039 | **第三轮异基座独立审查轮**（opencode/deepseek-v4.1-flash-free 单会话，与前两轮同基座 ⇒ 跨轮可比；审查项 A1–A14 含批次规划与 git 化脱敏两大专项） | [任务书](./audit/INDEPENDENT_PASS_20261228_TASK.md) / [审查报告](./audit/INDEPENDENT_PASS_20261228_REPORT.md) / [原始输出](./audit/INDEPENDENT_PASS_20261228_RAW.txt) | 审查前后零改写证明（git 工作树对账 + 基线复算）；22 条发现（1P1 + 21P2）+ 3 观察 + 2 无法判定全部作者侧逐条复核属实并同批处置；M7 样本 44 登记 | done（2026-12-28 审查处置轮：22 条发现全部核实属实——判定表跨轮读数滞后 11 条为最大簇（读数列已更新而结论列滞留）、CHECKLIST 2 / CODE_WIKI 2 / IMPLEMENTATION 2 / SPEC_PROCESS 1 / PUBLISHING 1 / PROGRESS 1 / 批次规划 1 / 任务书自指 1P1；处置 = 全部同批修正 + 判定表 §7 固定刷新清单采纳（观察 3）+ IMPL 小节号采纳（观察 1）；观察 2 暂不整改（措辞增益 vs 四文档版本级联成本，现文已含「未证实不引」语义）；作者侧另自检 1P2 = 基线生成时序缺陷（已重生成留痕）；无法判定 2 条如实登记（外部 URL 当前在线状态 / GitHub 远端实态）） |
| P-040 | **版本级联同批绑定单步脚本化**（rs-s9ver 拦截面的执行侧根治——五连犯同型：样本 47 二连 / 48 / 51 / 52 / 54 均为受管文档 bump 时漏同步 CODE_WIKI §9 索引行版本列，机制逐次全拦零逃逸但执行侧纪律未根治） | [M7 样本 47 / 48 / 51 / 52 / 54](./M7_EVIDENCE_LOG.md) / [scripts/repo_stats.py](../scripts/repo_stats.py)（rs-s9ver 对账——检出面已机制化） / [CODE_WIKI §9](../CODE_WIKI.md)（被漏同步面） | 产出 `scripts/cascade_bump.py`：给定（受管文档路径, 新版本号）原子执行 ① front-matter version bump ② CODE_WIKI §9 对应索引行版本列同步 ③ 判定表版本注记追加位预留——单步不可分裂，同批绑定由脚本保证而非执行者纪律；验收 = 对历史五连犯场景逐一复测（脚本产出必过 rs-s9ver）+ 单元测试 + 全仓演示跑一轮零违规 | pending（2026-12-29 登记：B1-T01 派发轮教训升级提议（M7 样本 54），用户裁决「登记 P-040」） |

## 2. 三域视图

| 域 | 条目 | 状态 |
|----|------|------|
| 治理 | P-001 ~ P-010 | 全部 done |
| 独立审查 | P-016、P-017 | 全部 done |
| 独立审查（第二轮，双基座交叉） | P-030、P-031 | 全部 done |
| 独立审查（第三轮） | P-039 | done |
| 级联纪律机制化 | P-040 | pending |
| 独立审查周期化 | P-029 | pending |
| 偏离收敛 | P-018、P-019、P-020、P-021、P-022 | done |
| 证据升级 | P-011 | done |
| 上游登记 | P-023 | pending |
| 残余边界 | P-024、P-025 | pending |
| 源质量与交叉验证 | P-026 | done |
| 噪音源处理 | P-027 | done |
| 设计与实现落地 | P-012、P-013 | done |
| 调研空洞收敛 | P-032、P-033、P-034 | done |
| 设计决策支撑收敛（D9 PIT） | P-035 | done |
| 设计决策支撑收敛（D10 证据综合层） | P-036 | done |
| 调研留白收敛 | P-037 | done |
| 实施批次规划 | P-038 | done |
| 实现 | P-014 | done |
| 持续维护 | P-015 | pending |

## 3. 执行顺序

```
P-011 已完成（2026-12-24 取证轮：11 项假设升级为 A-22 ~ A-35，5 项留假设区并细化查证路径）
P-012 已完成（2026-12-25 取证轮：FIBO 域级 25 类目 + FIRE 类型级 13 实体/18 关系全量映射，机械核验协议 4/4 PASS；映射表可机械核验）
P-013 已完成（2026-12-25 取证轮：基准向量集 GV-01~GV-12 落地（DESIGN v1.7 §2.8），机械核验协议 12/12 PASS；每个口径附输入 + 期望输出）
P-014 已解除（2026-12-28 用户裁决「解除 P-014 进入 B0 实施启动」，ADR-0007 / DEC-030）：转 in-progress——B0 实施启动批开工；DEC-026 前置生效：施工依据 = docs/B0_DETAIL_DESIGN.md（实施级细化设计，已产出），不得按 DESIGN 正文直接施工；B0 退出门禁 = 批次规划 B0 行四项
P-014 已完成（2026-12-28 B0 收官轮，M7 样本 51）：B0 批四件任务（B0-T01 至 B0-T04）全落位，退出门禁四项主控全过，M-0 达成（release 0.1.0-empty 首发）；转 done
P-040 已登记（2026-12-29，M7 样本 54 / 55）：版本级联单步脚本化——rs-s9ver 五连犯的执行侧根治，pending 待实施

P-015 独立周期（季度回流）
P-016、P-017 已完成（异基座独立审查轮及其处置）
P-030、P-031 已完成（第二轮异基座独立审查轮（双基座交叉）及其处置）
P-018 已完成（上游 ADR-0012 v1.1 已裁定：A-E1 变体成立、**以三要素为界**；A 标签与 A 计数口径不变）
P-019 已完成（C-5 层 B 写实收敛 + M7 样本 10 登记与派生视图级联）
P-020 已完成（P-018 裁决包成形 + 只读预审；**提交动作待人工裁决**）
P-021 已完成（预审 P2 修正 + 只读预审复跑；PR-1 / PR-2 的仓内可完成部分已做，**根因仍在上游 ⇒ 未关闭**）
P-022 已完成（上游裁定落地：5 条本机断言按三要素补齐 + 上游变更登记与重新基线 + 全链级联 + 终验）
P-023 待办（上游 CONSUMERS 登记——上游已受理转 Layer-1；本仓已 git 化（ADR-0006），可按标准 git 口径请求登记）。**git 化与脱敏发布机制落地（2026-12-26，ADR-0006 / 判定表 C-3 结案 + C-9 登记）**：真值仓 git 化（main、字节精确、单一快照 e679eba）+ 发布仓 = sanitizer 机械脱敏投影（github.com/StormstoutLau/finance_ontology，敏感残留零命中门禁）；**每治理轮收尾追加固定步骤「真值仓 commit → 投影 → 发布仓 push」**（发布机制说明见 [PUBLISHING.md](./PUBLISHING.md)）
P-024、P-025 待办（残余边界：内容锚外部可得性补强 / NASEM·ACM 并入判据释义——须先评审计数口径影响）
P-026 已完成（2026-12-25：提案评审修改后采纳（样本 25）后落地——适配层生效词表 + RESEARCH §2.5 逐条登记（32 条回填）+ M7 §6 交叉验证矩阵与 M10 门禁定义 + 判定表 C-7；机械执行属 P-014）
P-027 已完成（2026-12-25：提案评审修改后采纳（样本 25）后落地——适配层 §3.1 + RESEARCH §2.5 四列与附录 C 三态分列 + M7 §7 与 M11 门禁定义 + 判定表 C-8；机械执行属 P-014）
P-028 已完成（发现编号别名对照表 + 5 件历史制品「编号已迁移」注记；F2K-DIS-020 结案）
P-029 待办（多形态独立审查周期化——季度回流期固定动作：异基座会话 + 同基座会话 + A 站子代理机械审计（AUDIT-T01 先例，2026-12-28 用户裁决纳入——派发协议模板沉淀，周期执行挂 P-015 季度窗口））
P-032 已完成（2026-12-25 调研轮，M7 样本 32：A-38 ~ A-43 六条直取 + 现状盘点无缺口 + C-6 判据闭合——F2K-DIS-021 转 resolved，残余边界 7 → 6 条）
P-033 已完成（2026-12-25 调研轮，M7 样本 33：A-44 / A-45 直取 + DA-3 支撑强度弱 → 中 + C-2 判据闭合——F2K-DIS-022 转 resolved，残余边界 6 → 5 条）
P-034 已完成（2026-12-25 合并调研轮，M7 样本 34：A-46 ~ A-49 四条直取 + 三面现状盘点无缺口——F2K-DIS-023 转 resolved，残余边界 5 → 4 条；调研空洞收敛域全部闭合）
P-035 已完成（2026-12-26 调研轮，M7 样本 37：A-50 ~ A-52 三条直取 + DA-9 支撑强度弱 → 中 + 现状盘点无缺口——F2K-DIS-024 转 resolved，残余边界 6 → 5 条）
P-036 已完成（2026-12-26 调研轮，M7 样本 38：A-53 ~ A-55 三条直取 + DA-10 支撑强度弱 → 中 + 现状盘点无缺口——F2K-DIS-025 转 resolved，残余边界 5 → 4 条；设计决策支撑缺口收敛域（D9 / D10）全闭合）
P-037 待办（假设区清剿 + DA-11 自证合并轮——调研留白收敛：H2 / H3 / H13 / H14 四条假设查证 + D11 三分类对标或自证；用户裁决 2026-12-27，源自总纲调研覆盖分析轮的显式留白清单；全部闭合后总纲调研覆盖即 100%，仅余 H7 实施期与 BQL 外部依赖两条结构性留白——**P-037 已完成（2026-12-27 调研轮，M7 样本 41：六条直取 + 假设区收缩 5 → 2 + DA-11 升中，总纲调研覆盖的可推进留白全部闭合）**）
P-038 已完成（2026-12-28 批次规划轮，M7 样本 43：产出 docs/IMPLEMENTATION_BATCH_PLAN.md——B0~B6 七批拆解 + 里程碑 M-0 ~ M-6 + 依赖图与准入协议 + 与治理待办衔接；P-014 解锁 = B0 唯一前置开关，批次规划本身不依赖解锁、不触碰 ADR-0003 边界）
P
-
0
3
9
 
已
完
成
（
2
0
2
6
-
1
2
-
2
8
 
第
三
轮
异
基
座
独
立
审
查
执
行
与
处
置
，
M
7
 
样
本
 
4
4
：
o
p
e
n
c
o
d
e
 
同
基
座
跨
轮
可
比
；
2
2
 
条
发
现
 
+
 
基
线
时
序
 
1
 
=
 
2
3
 
处
形
态
 
I
I
 
全
部
同
批
处
置
；
判
定
表
读
数
滞
后
簇
连
续
三
轮
复
发
 
⇒
 
§
7
 
固
定
刷
新
清
单
采
纳
）
```

## 4. 诚实边界

- 本仓**无事件流**（未接入 `tools/spec_runner`），故 `done` 状态由「四文档齐备 + front-matter 齐备」派生，粒度粗于上游。
- P-014 标记 `blocked` 的原因不是资源不足，而是**用户已确认交付形态为「仅设计文档」**——解除该边界是用户的决策，不是技术阻塞。
- **残余诚实边界已登记为发现并挂待办**（M7 样本 15 残余边界登记轮起）：F2K-DIS-014（本地路径资产的**外部可得性**：内容锚只保证同一性，不保证第三方可得性）、F2K-DIS-015（NASEM·ACM 两条已由上游补直取但**未并入本仓正文**）、F2K-DIS-016（上游「只前向」条款 ⇒ 上游存量无 URL 的 A 类行不追溯）。三条均为 **open**，各挂 pending 待办（P-024 / P-025 / P-015）⇒ **不得宣称已关闭**。**M7 样本 16 / 17 又各增一条**：F2K-DIS-017（源质量分层缺失）/ F2K-DIS-018（交叉验证机制不足）/ F2K-DIS-019（低密度高噪音源处理机制缺失）⇒ **残余边界共 4 条**（F2K-DIS-013 ~ F2K-DIS-016——均为早期上游可得性与登记类边界；F2K-DIS-021 / F2K-DIS-022 / F2K-DIS-023 / F2K-DIS-024 / F2K-DIS-025 已分别随 P-032 / P-033 / P-034 / P-035 / P-036 调研轮（M7 样本 32 / 33 / 34 / 37 / 38）转 resolved 移出），与判定表 §6.1 与 M7 §4 **同源、同条数**；F2K-DIS-017 / 018 / 019 已随 P-026 / P-027 落地轮（M7 样本 26）转 `resolved` 并移出；F2K-DIS-002 / F2K-DIS-003 已分别随 P-012 / P-013 结案转 `resolved`；**样本 18 新增的 F2K-DIS-020 已于样本 19 结案**（别名对照表 + 历史制品注记）。
- **上游递交与受理均为人工动作**：本仓对 `%SPEC_WORKFLOW_ROOT%` / `%SPEC_RUNNER_ROOT%` 全程零写入。上游受理本仓裁决包后发生**受控变更**（11 文件改 + 2 新增），旧基线（20261223）自此 mismatch = 11，**不再代表「零写入」** ⇒ 该段变更按「上游变更登记」记账，并出新基线 [UPSTREAM_BASELINE_20261224.sha256](./audit/UPSTREAM_BASELINE_20261224.sha256)。
- **spec 四文档为本项目路线总纲，不可直接实施**（用户裁决 2026-12-25，[DEC-026](./decisions/DECISION_REGISTRY.md)）：四文档承载路线、契约与门禁**定义**；任何实现动作（含门禁 M10 / M11 的 CI 触发执行、清洗管线实跑）都属实现期，且实施前须先产出实施级细化设计，不得按 DESIGN 正文直接施工。