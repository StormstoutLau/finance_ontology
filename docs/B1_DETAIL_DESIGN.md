---
id: F2K-B1-DETAIL
type: design
version: 1.1
status: verified
date: 2026-12-29
depends: [F2K-BATCH-PLAN, F2K-B0-DETAIL, F2K-ADR-0007]
upstream: null
---

# B1 实施级细化设计 · 学术线抽取批（P1 前半）

> **定位**：DEC-026 前置的**施工依据**——spec 四文档为路线总纲、不可直接实施，本文档把批次规划 B1 行（= [DESIGN §9.5](../spec/finance2kg-knowledge-engineering/DESIGN.md) P1 前半）细化到**可施工粒度**。**索引式写法**（DEC-028）：判据与语义一律引用总纲章节号，不重复正文。
> **两项用户裁决（2026-12-29，批启动时）**：① **运行时载体 = 直接上 PostgreSQL 栈**（PG 17 + pgvector，与 DESIGN §9.3 总纲选型零距离——不走中间轻载体）；② **E3 语义抽取的模型调用 = 任务卡小批量**（走 RPC agent-cli 正式通道调 A 站模型，D7 契约 + 台账 + accept 全留痕——不做 API 直连批量）。
> **运行时约束**：主控侧管线 = Python 3.10+（既有 %PAPER_ROOT% 依赖面：pydantic / structlog / rapidfuzz / PyMuPDF / lxml 等，见 §4）；知识库数据面 = PostgreSQL 17 + pgvector（用户裁决）；治理面（三校验器与 B0 件）维持纯标准库不变。

## 0. B1 范围与产出边界

| 项 | 内容 |
|----|------|
| 范围 | 批次规划 B1 行任务面：L1 canonical Document/Chunk/Table 三类记录落库（[DESIGN §3.3](../spec/finance2kg-knowledge-engineering/DESIGN.md)）、E1–E4 抽取管线（DESIGN §4）、首批 claim、敏感度分级驱动的模型路由（T10，DESIGN §3.4/§4.6）、抽取小样本实测（H7 假设校准首测，M-1 前半） |
| **不在 B1** | claim family 归族与 null_result 标注（B2——P1 后半）、gold set 全量固化（B2 交付点 H7 完整校准）、口径线（B3）、消歧（B4）、向量索引（B4 消歧需要时）、服务面（B6） |
| 输入 | Paper_Organized_v2（2463 PDF，两级主题树）+ Paper_Organized_v2_report.json（2487 条整理元数据）+ paper_cli / phase2 既有基建 + pilot_distill 四脚本（见 §2） |
| 准入（M-1 前半） | 抽取 precision ≥ 0.90、locator 完整率 ≥ 0.95、数值复现 ≥ 0.85（首次实测 = H7 假设校准启动；未达标按 DESIGN §9.5「不降阈值」延期修正，禁降阈） |

## 1. 运行时与部署（用户裁决：PostgreSQL 栈）

| 组件 | 形态 | 现状与动作 |
|------|------|-----------|
| PostgreSQL 17 + pgvector | 主存储 + 向量（DESIGN §9.3） | **未安装**（主控无 psql/pg_config；psycopg2-binary 2.9.12 驱动已在）——B1-T0 安装部署（Windows 安装器 + pgvector 扩展；建库 `finance2kg`、专用用户、DDL 由 B1-T01 交付） |
| GROBID 服务 | E1 学术 PDF 结构解析（%PAPER_ROOT% phase2 既有通道） | `paper_cli/phase2/deploy_grobid.py` 既有部署脚本（需 Docker 或 Java 运行面——B1-T0 部署自检） |
| MinerU 3.4.0 / Marker | E1 主提取器 / 备选（%PAPER_ROOT% optional 依赖） | 按 %PAPER_ROOT% pyproject 的 optional 块单独安装（避免 torch 污染 base env——沿用其隔离约定）；PyMuPDF 1.27.2.3 兜底已在 |
| DuckDB | 批量分析（DESIGN §9.3） | 分析位组件，B1 可选（小样本期 pandas/SQL 足够） |
| A 站模型 | E3–E4 语义抽取执行（用户裁决：任务卡小批量） | flash-next-a（A 站 halogen qwen3.8-flash-next，local-only 轨）——沿用 B0 派发协议模板（agent-cards/B0-T0N.md 形态） |

> **部署纪律**：B1-T0（主控侧环境准备）不是子代理件——安装/服务部署在主控执行，产出 = 环境自检报告（psql 连通 / GROBID /health / MinerU 冒烟）；服务与凭据不入 git（.gitignore 增 `*.env` / `db_password*` 面）。

## 2. 输入面实态登记（与总纲声明的差异如实留痕）

| 输入资产 | 实态（2026-12-29 探测） | 与 DESIGN §9.5 P1 输入声明的关系 |
|---------|------------------------|-------------------------------|
| `Paper_Organized_v2/` | **2463 个 PDF**，两级主题树（12+ 域 / 子题），如 `04_Asset_Pricing/01_Factor_Models/` | 一致（「直接作为 L1 canonical 的 Document 输入，无需重扫」——指无需重新收集归档；E1 解析仍须执行） |
| `Paper_Organized_v2_report.json` | **2487 条整理记录**（source_path / target_path / new_filename / title / authors / year / classification_method / classification_confidence / metadata_source / metadata_confidence） | **paper_index.db 的实际等价物**（见下行） |
| `paper_index.db` | **不存在**（全盘 find 零命中） | **与总纲声明的漂移**：DESIGN §9.5 P1 输入面写「Paper_Organized_v2 + paper_index.db」，后者已不在（被 phase2_tasks.db 任务队列形态取代）——B1 以 report.json 为 Document 元数据索引面，此漂移登记为本节、不回改总纲（总纲声明的历史形态 vs 实态，R-E 判据口径面留痕） |
| `phase2_tasks.db` | extraction_tasks 表（pdf_path / pdf_hash / status / triage_json / grobid_tei_path / markdown_path / quality_score 等 14 列）**空队列**（0 行）——GROBID→TEI→Markdown 解析队列骨架 | E1 解析的任务队列基建（B1 复用其 schema，不重建） |
| `paper_cli/`（scanner / extractor / classifier / normalizer / organizer / schemas / rules / tests）+ `phase2/`（pipeline / grobid_client / deploy_grobid / task_store / quality / server） | 可运行完整实现（V1.1-19：**直接调用而非重写**） | E1 管线主体 = 调 paper_cli.phase2 |
| `pilot_distill/` 四脚本 | nli_equivalence / hypothesis_overlap / d2_numerical_replication / methodology_router | B1 用 d2_numerical_replication（数值复现判据）；其余三个属 B2/B4 面 |
| 敏感度纪律 | %PAPER_ROOT% AGENTS.md 的 sensitivity: local-only 约定 | T10 路由输入（§5）；**全部语料按 local-only 处理**（未发表观点在内——B1 不做远程大模型调用，与用户裁决一致） |

## 3. L1 canonical PostgreSQL schema（B1-T01 交付件）

- **六类记录六表**（`document` / `chunk` / `table` / `series` / `entity_record` / `provenance_record`）+ `claim` 表（E4 产出）+ `extraction_run` 运行表（manifest 复现锚落库）。
- 字段级 = DESIGN §3.3 表 + [B0 records.json](../knowledge_base/ontology/schema/records.json) 骨架字段（三时间字段 valid_from / valid_to / known_at 全表贯通；records.json 的 $defs 为 schema 真值，DDL 与其对齐）。
- 去重键（DESIGN §3.3）：document 表 = DOI → arXiv ID → SSRN ID → 标题模糊（rapidfuzz ≥ 0.85）+ 作者首字 + 年份 → 内容哈希（`content_hash` 列唯一约束 + 冲突复核队列表）。
- 敏感度与发布权：`sensitivity`（public/internal/local-only）与 `publish_rights` 列落 document 表（T10 路由与 B6 发布过滤的读取位）。
- **DDL 版本化**：`schema_migrations` 表（版本号 + 应用时间 + 语义），DDL 变更只增不改（对齐 §3.6「禁止原地改写」纪律）。
- pgvector 扩展启用（`CREATE EXTENSION vector`）但 **B1 不建向量索引**（消歧属 B4——预留列/索引推迟，避免 B0 纪律「不做无当期消费者的设计」）。
- 验收：`psql -c "\dt"` 七表齐 + B1-T01 自带 SQL 自检脚本（插桩六类记录各一条 → 校验三时间字段与去重键 → 清除）。

## 4. E1–E2 解析与角色化管线（B1-T02，主控侧运行）

- **E1 结构解析 = 直接调用 `paper_cli.phase2`**（pipeline.py / grobid_client.py / task_store.py）：GROBID TEI（学术结构）→ MinerU/Marker（版面）→ PyMuPDF（兜底），phase2_tasks.db 队列承载（复用其 14 列 schema）。
- **解析层四条强制要求**（DESIGN §4.2，逐条落位）：
  1. **页码锚点**：chunk 必带 `## Page N` 级锚点（locator 落页前提）——解析产物质检规则进 `quality.py` 校验面；
  2. **公式编号与表格编号保留**（定理/公式/表引用边的前提）；
  3. **表格原始数值与单位**：不做单位换算（换算在 L1 规范化统一）；
  4. **解析失败显式队列**：失败进 `extraction_tasks.status='failed'` + last_error，禁止静默跳过。
- **E2 角色化**：章节角色（摘要/方法/实验/结论/附录）标注——小模型/规则档（DESIGN §9.3 分级路由：E1–E2 = 规则 + 小模型，不上大模型）。
- 产出：`chunk` 表落库（type/locator/text/tokens/headings_path 齐备）+ 解析质量报告（可解析率 / 失败清单）。

## 5. E3–E4 语义抽取与断言合成（B1-T03 管线件 + B1-T04 实测）

- **抽取契约**：DESIGN §4.3 七元组（methods / theorems / models / datasets / empirical_findings / claims / metric_specs + factors / assets_mentioned / tags）——扩展自 %PAPER_ROOT% 五元组，JSON 契约文件外置（`knowledge_base/extraction/contract_v2.json` 形态，extraction_version 字段随管线版本）。
- **三条硬规则**（DESIGN §4.3，逐条门禁化）：① canonical_id 必须来自受控词表（`rules/vocab.json`——B0 空表骨架在 B1-T03 随首批抽取初始化首批词条 + `new_candidate` 旁路准入流程）；② locator 必填（缺页/表号 → `locator_missing` 不得进 E4——G1 门禁位）；③ 未知即未知（null 允许 + `unknown_fields` 列出——越界断言率 ≤ 0.02 的第一道防线）。
- **E3 调用形态（用户裁决）= 任务卡小批量**：每批 N 篇（首测期 N=10~20）一张任务卡，走 agent-cli.ps1 正式通道（D7 契约 + accept 命令断言产物 = 七元组 JSONL 可解析 + locator 覆盖率机械断言）——A 站 flash-next-a、local-only 轨、台账 ledger 全留痕。批内幂等：同批重跑以 extraction_run_id + doc_id 幂等键。
- **E4 断言合成**：E3 结果 + 证据定位组装 claim（statement / claim_type / subject / predicate / object / scope / evidence_locator / confidence）——DESIGN §4.1「E3 与 E4 分离」纪律：E3 产物（候选实体关系）独立落库可复用，E4 组装层单独可测。
- **自检回路**（DESIGN §4.4）：抽取产物过结构校验 + 自洽性检查（纯规则档——schema 校验不用模型，DESIGN §9.3）；REJECT 隔离不进下游。
- **复现锚**：每批抽取的 pipeline_run_id + 模型指纹 + 提示词哈希 + 种子写 `extraction_run` 表（manifest 复现字段的结构化位，批次规划回滚点）。

## 6. G1 数据门禁真实运行（B0 骨架的实测激活）

- [B0 gatekeeper](../knowledge_base/quality/gatekeeper.py) 的 G1（数据门禁）由「空数据通过」转**真实执行**：四类质量校验（DESIGN §3.4：完整性 ≥ 0.99 / 唯一性冲突 ≤ 0.001 / 时效性 SLA / 可解析性 ≥ 0.95）以 SQL 读数实现，reading 写真实值。
- **越界断言硬门禁**（DESIGN §9.6 ≤ 0.02）：critic 级检查（无证据支撑断言检出）+ 抽样人工——B1 首测期机械面 = locator_missing 率 + unknown_fields 完备性两读数，人工抽样面在小样本实测轮执行。
- G1-PIT 四检查在真实查询面首次有效（known_at 贯通校验——document.known_at = 出版/入库可知时间）。

## 7. 源注册表 S1 逐源登记（B1-T01 组成部分）

- `source_registry.json` 首批登记：S1-001（Paper_Organized_v2 全集）+ 子源粒度按需（GROBID/MinerU/Marker 为**工具**非源，不登记为 source；元数据服务 CrossRef/arXiv 属 S3 公开网络源，登记 id 但 B1 不接入）。
- 七字段填实（tier=S1 / sensitivity=local-only（%PAPER_ROOT% AGENTS.md 约定继承）/ publish_rights=internal-only（派生知识仅内部——最严继承）/ pit_semantics={as_of_supported: true, vintage_field: null, restated_field: null} / health={probe: 报告件路径, last_status: ok, last_check}）。
- `odcs_contract` 维持 `null` 占位（B3 批逐源补齐——B0_DETAIL_DESIGN §2 显式声明占位合法性）。

## 8. 小样本实测与 H7 校准首测（M-1 前半交付）

- **样本面**：≥ 20 篇、覆盖 ≥ 3 个主题域（分层抽样：原生英文 / 原生中文 / 扫描件各 ≥ 1——DESIGN §8.2 切片化纪律的缩小版）。
- **gold set v1 首建**（B2 交付点的前置面）：小样本人工标注（抽取实体/关系正确性 + locator 真伪 + 数值复现期望）——标注件 `knowledge_base/extraction/goldset_v1.jsonl`。
- **三判据实测**：抽取 precision（gold set 人工确认比例）、locator 完整率（自动统计）、数值复现通过率（d2_numerical_replication 直接调用）——H7 假设校准首测报告 `docs/B1_H7_FIRST_TEST_REPORT.md`（实测值 vs 阈值 0.90/0.95/0.85 逐项对账，未达标 → 延期修正管线复测，禁降阈）。
- **B1 退出门禁 = M-1 前半**：三判据达标 + G1 真实运行绿 + 解析质量报告（失败率显式）+ gold set v1 首建件在库。

## 9. B1 退出门禁对账表（批次规划 B1 行逐项映射）

| 批次规划 B1 门禁 | 本设计执行位 | 验收命令 |
|----------------|-------------|---------|
| 抽取 precision ≥ 0.90 | §8 gold set 实测（首测报告 §precision 节） | H7 首测报告实测值 ≥ 0.90 |
| locator 完整率 ≥ 0.95 | §8 自动统计（chunk/claim 表 SQL 读数） | `gatekeeper run --gates G1` reading ≥ 0.95 |
| 数值复现 ≥ 0.85 | §8 d2_numerical_replication 批跑 | 首测报告实测值 ≥ 0.85 |
| L1 canonical 落库 | §3 九表全建（六类记录六表 + claim + extraction_run + schema_migrations）+ 小样本三域数据在库 | `psql \dt` 九表 + 数据表行数 > 0 |
| 敏感度路由 T10 | §5 任务卡 local-only 轨 + §7 注册表字段 | 台账 ledger sensitivity 列全 local-only |

---

> **诚实边界**：本设计覆盖 B1 批（P1 前半）；B2 施工前按同纪律产出 B2 细化设计。**输入面漂移**（paper_index.db 不存在，§2）以本节登记，不回改总纲。Marker/PaddleOCR 版本号为待复核设计参考值（DESIGN §4.2 原注）——实跑前复核。**环境依赖**（PG17 安装、GROBID 服务、MinerU/Marker 安装）是 B1-T0 主控侧前置，任一不可达则 B1 延期并如实登记，禁以「轻载体替代」降级（用户裁决 2026-12-29）。schema 字段在施工中允许微调，微调留痕于 lines.json 的 ontology_version history 并同步本设计版本（B0_DETAIL_DESIGN 诚实边界同款）。判据语义以总纲为唯一真值源。
