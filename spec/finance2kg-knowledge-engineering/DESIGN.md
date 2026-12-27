# 设计文档：金融投研领域知识工程体系 · 总体架构设计方案

---

id: finance2kg-knowledge-engineering-DESIGN
type: design
version: 1.19
status: verified
date: 2026-12-25
depends: [finance2kg-knowledge-engineering-RESEARCH]
upstream: null
---

> **Feature**：finance2kg-knowledge-engineering
> **创建日期**：2026-12-23
> **状态**：verified（设计已定稿；**文档状态不等于实现存在**——本仓交付形态为仅设计文档，见 [ADR-0003](../../adr/ADR-0003-design-only-delivery-boundary.md)）
> **Spec 步骤**：Step 3–4（设计 → 设计 Review）
> **基于调研**: [RESEARCH.md](./RESEARCH.md) v1.14
> 版本: v1.19 | 上一版本: v1.18（2026-12-27）| 变更依据: v1.1~v1.2 落实评审 V1.1-01~21；v1.3 增 DC1 front-matter、§9.8 归位与 §10.6 合规说明；v1.4 为引用同步版（「基于调研」→ RESEARCH v1.1）；v1.5 为引用同步版 2（→ RESEARCH v1.2）；v1.6 = P-012 对齐映射表落地；v1.7 = P-013 基准向量集落地（§2.8 GV-01~GV-12 + 机械核验协议 + 三处求值语义裁决）；v1.8 为引用同步版 3（「基于调研」→ RESEARCH v1.4）；**v1.9 = P-026 / P-027 总纲回写**——新增 §3.9 三轴设计节（源质量 Q 轴 / 交叉验证 X 轴 / 材料处理轴）+ §8.7.1 CI 门禁表增 M10 / M11 两行；**v1.10 为引用同步版 4**（「基于调研」→ RESEARCH v1.5；P-032 威胁模型专项调研的 A-38 ~ A-43 断言登记全部落 RESEARCH §2，DESIGN 设计内容不变）；**v1.11 为引用同步版 5**（「基于调研」→ RESEARCH v1.6；P-033 口径契约调研的 A-44 / A-45 断言登记落 RESEARCH §2，DESIGN 设计内容不变）；**v1.12 为引用同步版 6**（「基于调研」→ RESEARCH v1.7；P-034 合并调研轮的 A-46 ~ A-49 断言登记落 RESEARCH §2，DESIGN 设计内容不变）；**v1.13 为引用同步版 7**（「基于调研」→ RESEARCH v1.8；支撑审计轮的 §3.3 DA 表 D9–D11 补行与 §4.2 映射表补行全部落 RESEARCH，DESIGN 设计内容不变）；**v1.14 为引用同步版 8**（「基于调研」→ RESEARCH v1.9；P-035 / P-036 待办登记轮的 DA-9 / DA-10 表述更新落 RESEARCH，DESIGN 设计内容不变）；**v1.15 为引用同步版 9**（「基于调研」→ RESEARCH v1.10；P-035 调研轮的 A-50 ~ A-52 断言登记落 RESEARCH §2，DESIGN 设计内容不变）；**v1.16 为引用同步版 10**（「基于调研」→ RESEARCH v1.11；P-036 调研轮的 A-53 ~ A-55 断言登记落 RESEARCH §2，DESIGN 设计内容不变）；**v1.17 为引用同步版 11**（「基于调研」→ RESEARCH v1.12；P-037 待办登记轮的 DA-11 表述更新与附录 C 轮注记落 RESEARCH，DESIGN 设计内容不变）；**v1.18 为引用同步版 12**（「基于调研」→ RESEARCH v1.13；P-037 调研轮的 A-56 ~ A-61 断言登记与假设区收缩落 RESEARCH，DESIGN 设计内容不变）；**v1.19 为引用同步版 13**（「基于调研」→ RESEARCH v1.14；P-037 续轮的 A-62 断言登记与 H3 转态落 RESEARCH，DESIGN 设计内容不变）
> 版本链: v1.0 → v1.1 → v1.2 → v1.3 → v1.4 → v1.5 → v1.6 → v1.7 → v1.8 → v1.9 → v1.10 → v1.11 → v1.12 → v1.13 → v1.14 → v1.15 → v1.16 → v1.17 → v1.18 → v1.19（留存状态见 §10.4）
> 交付形态: 仅设计文档（按需求确认，不产出可运行文件）
> 数据源接入: 本地已有资产 + 公开网络数据为主；专业金融数据源（Wind/iFinD 等）只定义接口规范，不实跑
> 本体覆盖: 投研全域三线合一（学术概念线 / 市场实体线 / 数据口径线）
> 参考基线: NVIDIA Auto Ontology、%PAPER_ROOT%、%TEXTBOOK_ROOT%、%SEMANTICA_ROOT%
> 断言与证据: 本文件的事实性外部引用见 §9.2 与附录 B；逐条断言的证据强度统一登记在 [RESEARCH.md](./RESEARCH.md) §0 与附录 B / 附录 C

---

## 目录

- [0. 文档定位与设计决策](#0-文档定位与设计决策)
- [1. 总体架构](#1-总体架构)
- [2. 本体与图谱模型](#2-本体与图谱模型)
- [3. 底层数据源管理](#3-底层数据源管理)
- [4. 知识抽取与打标](#4-知识抽取与打标)
- [5. 知识消歧与融合](#5-知识消歧与融合)
- [6. 知识更新迭代](#6-知识更新迭代)
- [7. 版本管理](#7-版本管理)
- [8. 质量评估](#8-质量评估)
- [9. 复用方案、技术选型与实施路线](#9-复用方案技术选型与实施路线)
- [10. 修订记录](#10-修订记录)
- [附录 A. 关键术语对照表](#附录-a-关键术语对照表)
- [附录 B. 参考来源](#附录-b-参考来源)

---

## 0. 文档定位与设计决策

### 0.1 目标与范围

本文档定义一套**金融投研领域知识工程体系**，覆盖需求中的七个环节：整体知识库架构设计、底层数据源管理、知识抽取打标、知识消歧融合、知识更新迭代、版本管理、质量评估。

体系的核心命题是：**投研知识不是"文档集合"，而是"有口径、有证据、有时效、可复算的断言网络"**。因此架构的第一原则是把三件事从一开始就绑死：

1. **知识单元是 claim（断言）**，不是 chunk，不是 node。chunk 是检索粒度，node 是存储粒度，claim 才是知识粒度——它必须携带"陈述 + 证据 + 口径 + 有效期 + 置信度"。
2. **口径（metric_spec）是一等公民**。同一个"波动率"在不同计算下不是同一个知识对象。没有口径层，指标问答必然产生口径漂移型幻觉。
3. **可复算性优先于完备性**。宁可少收一条知识，不可留下无法回溯到来源与计算步骤的结论。

范围界定：

| 维度 | 本期覆盖 | 不在本期范围 |
|------|---------|--------------|
| 数据源 | 本地论文库/教材资产、arXiv/CrossRef 等公开学术 API、公开宏观与披露数据 | Wind/iFinD/Choice 等付费源的实跑接入与凭证管理 |
| 本体 | 学术概念 + 市场实体 + 数据口径三线合一 | 交易系统、实时行情流、交易执行链路 |
| 知识形态 | 文献知识、指标口径、因子定义、实体映射、实证结论 | 非结构化的分析师聊天记录、即时通讯内容 |
| 产出 | 架构设计、schema 与规则设计、质量门禁设计 | 完整实现、部署、压测 |

### 0.2 关键设计决策

| # | 决策 | 取舍理由 | 拒绝的替代方案 |
|---|------|---------|---------------|
| D1 | 采用 **Auto Ontology 的"六问"本体模型**作为顶层语义框架 | 它把"本体"从静态 schema 升级为可回答业务问题的语义契约，与投研场景"这个指标是什么/怎么算/能不能用"高度同构 | 纯 RAG 向量库（无法回答口径与可信度）；纯图数据库 schema（无治理与认证环节） |
| D2 | 引入 **claim 一等公民 + claim 冲突网络** | 实证结论会被后续研究证伪、推翻、修正；只存 node+edge 的图谱无法表达"这条结论被推翻了" | 只保留"最后写入值"的覆盖式更新（会静默丢失争议） |
| D3 | **口径独立建模**，指标概念（concept）与指标口径（metric_spec）分离 | "Sharpe ratio"是一个概念，但存在十余种计算口径（无风险利率取 0/3M/1Y、是否年化）；不分离则无法回答"用的是哪个口径" | 把口径写成指标节点的一个自由文本属性（无法校验、无法复算） |
| D4 | **双时间模型**（valid_time / transaction_time） | 因子定义与指标口径会随时间变更（如 F-F3 因子口径演进、信用评级方法改革）；需要能同时回答"某个时点当时的定义是什么" | 单时间戳（无法回测复现历史口径） |
| D5 | **质量门禁前置到流水线入口**，参考 %TEXTBOOK_ROOT% 的 gatekeeper 三门禁 | 缺陷在下游只会被放大；门禁前置能把"错误数据进入知识库"变成可阻断事件 | 事后审计（发现时已污染下游索引与向量库） |
| D6 | **形式化门禁分级使用**：可形式化命题走 Lean4，其余走可执行数值属性测试 | %TEXTBOOK_ROOT% 已用 Lean4 做过定理级门禁且证明可行；金融投研中大量命题（公式、约束、恒等式）同样可形式化 | 全量形式化（成本不可控）；全量人工评审（不可扩展） |
| D7 | **保留全部冲突而非自动消解**，按置信度与证据等级分流到自动合并 / 复核队列 / 人工仲裁 | Auto Ontology 的"每轮编译重选推断链接、人工编辑持久保留"说明：静默消解会掩盖数据质量问题 | 一律 LWW（丢失争议历史）；一律人工（吞吐不可行） |
| D8 | **口径/映射层可追溯到字段级** | auto-ontology 的 Lineage 要求每个术语与属性指向源表源列；投研域进一步要求"指标→口径→数据字段→原始快照"四跳可追 | 只到数据集级（无法定位到具体数值） |
| D9 | **Point-in-Time 纪律**：事实查询必须绑定 as_of，可修订数据按 vintage 存（v1.1 新增） | 双时间模型解决"某时点当时的定义是什么"，但不解决"这个值在当时是否已经可知"；宏观与财务数据会被修订，未按 vintage 存的历史结论会在回测中引入前视 | 只存 valid_time（无法区分初值与修订值，历史口径不可复现） |
| D10 | **证据综合层**：claim family 归族 + null result 一等公民 + 族级证据等级（v1.1 新增） | 只有显著结果被写进论文；只存单条 claim 会系统性高估，且无法回答"这个假设到底有多少证据支持" | 单条 claim 存储（无法聚合成假设级结论）；显著结果过滤（把零效应与未报告混同） |
| D11 | **知识服务按查询三分类裁剪覆盖度**（v1.1 新增） | 纯数据查询、口径查询、证据结论查询的必需覆盖不同；一刀切要求"市场侧断言必须有文献证据"会拒答高频数据查询，或逼出伪造的文献 claim | 全量要求文献证据（知识库膨胀 + 噪声注入）；全量免证据（结论型问答失去可信度锚） |

### 0.3 参考基线与取舍

| 基线 | 它提供什么 | 我们怎么用 | 明确的边界 |
|------|-----------|-----------|-----------|
| **NVIDIA Auto Ontology** | 六问本体模型（Concept/Mapping/Relationship/Metric/Lineage/Certification）；Generate→Certify→Answer 三阶段；语义编译流水线；`check_answerable` 覆盖度门禁；答案附 SQL + steps 可核验；Apache Ossie 互操作 | 作为**语义层的骨架契约**与"不确定性处置"的行为模板 | 它面向"数据库→text-to-SQL"，我们面向"多源文档+市场数据→研究问答"。其"表/列"抽象需升级为"文档/概念/口径/标的"抽象；其 SQL 属性映射为金融口径表达式 |
| **%PAPER_ROOT%**（论文知识库） | PCRS 架构规范（模块化/规则外置/并行优先/防破坏/可观测/幂等）；5 阶段 Pipeline；9 节点 10 边 KG 设计；PDF 解析工具链选型（Marker/PaddleOCR/GROBID/PyMuPDF/MinerU）；去重规则（DOI 优先、标题模糊 0.85、期刊版优先）；元数据 API 链（arXiv/CrossRef/Semantic Scholar/OpenAlex/Unpaywall）；pilot_distill 的数值复现、NLI 等价性、假设重叠、方法论路由四件套 | 作为**学术线**的既有资产与流程基线；其"关键词表膨胀 +188%"的教训直接转为本体系的规则治理要求 | 论文分类/重命名已完成，不需要重新设计；本体系只消费其产出 |
| **%TEXTBOOK_ROOT%**（教材知识图谱） | LinkML 式 schema（`math_kg_schema.yaml`，class 带 layer 分层、slot 带 domain/range/priority）；gatekeeper 三门禁（preflight/endpoints/kg_backup）；critic 的 PASS/FIX/REJECT 判决与分级 issue；curator/refiner/reflection_agent 精修闭环；verification_ledger 审计台账；kg_dashboard 可视化；Lean4 证明门禁 | 作为**质量与治理工程范式**的来源，直接迁移到金融域；schema 写法模板、门禁协议、判决枚举原样复用 | 教材的"章节-定理-证明"结构与金融的"实体-指标-因子-证据"结构不同，类目需重构 |
| **%SEMANTICA_ROOT%** | 框架级模块谱系：ingest / parse / normalize / split / semantic_extract / **conflicts** / **deduplication** / kg / **ontology** / reasoning / **provenance** / context / **change_management** / **evals** / vector_store / graph_store / export / visualization / triplet_store | 作为**可选执行引擎**：六个被点名子系统（消歧融合→conflicts+deduplication、版本→change_management、质量→evals、本体→ontology、溯源→provenance）都有对应实现 | 其抽象面向通用文档语料；金融域的 claim/口径/双时间需要在其上做领域扩展；本期不绑定实现，仅在设计上标注适配点 |
| **Auto Ontology 的"确定性查询生成"** | 检索先解析到术语再生成查询，答案必带可核验步骤 | 直接映射为投研域"先解析到口径再复算，答案必带口径 + 证据链 + 计算步骤" | — |

---

## 1. 总体架构

### 1.1 五层架构

```
┌──────────────────────────────────────────────────────────────────────────┐
│ L4 应用层：研究问答 · 因子检索 · 口径查询 · 图谱可视化 · 差异对比        │
│     （每个答案必须携带：口径标识 + 证据链 + 计算步骤 + 置信度）           │
├──────────────────────────────────────────────────────────────────────────┤
│ L3 语义与推理层：本体治理 · 约束推理 · 覆盖度判定 · claim 冲突裁决      │
│     （Auto Ontology 六问的落地位；SHACL/规则校验；拒答优先于猜测）        │
├──────────────────────────────────────────────────────────────────────────┤
│ L2 知识层：本体图谱（claim / concept / metric_spec / asset / factor）   │
│     ＋ 向量索引 ＋ 结构化索引 ＋ 全量血缘 ＋ 认证与仲裁记录              │
├──────────────────────────────────────────────────────────────────────────┤
│ L1 规范化层：文档规范化 · 表格化 · 实体标准化 · 口径归一 · 跨语言对齐   │
├──────────────────────────────────────────────────────────────────────────┤
│ L0 数据源层：S1 学术 · S2 教材与笔记 · S3 公开网络 · S4 专业源（预留）    │
│     （统一 Connector 协议 + 数据源注册表 + 许可/敏感度/时效 SLA）         │
└──────────────────────────────────────────────────────────────────────────┘
```

各层职责边界：

| 层 | 职责 | 明确不负责 | 关键产物 |
|----|------|-----------|---------|
| L0 | 接入、登记、许可约束、原始留存 | 不做语义解释 | raw 落地物 + source registry |
| L1 | 格式统一、字段归一、ID 规范化、单位换算、语言对齐 | 不做真伪判断 | canonical 记录 + 映射表 |
| L2 | 承载知识本体与索引 | 不做检索策略 | 图谱 + 向量 + 结构化索引 + 血缘 |
| L3 | 规则推理、冲突裁决、覆盖度判定、认证 | 不做写入 | 推理结论 + 裁决记录 + 证书 |
| L4 | 面向研究员的交互与检索 | 不绕过 L3 直接读 raw | 研究产出 |

### 1.2 六问本体模型在投研域的映射

Auto Ontology 的核心洞见是：**本体 = 一组能回答六个问题的元素**。这个模型对投研域几乎可以逐字迁移，且比"类目 + 关系"的传统设计更能约束实现。

| 六问 | Auto Ontology 元素 | 金融投研域元素 | 落库形态 | 投研场景示例 |
|------|-------------------|---------------|---------|------------|
| **它是什么** | Concept：术语 + 描述 + 同义词 | `concept`：金融概念/方法/指标名/因子名 + 中英描述 + 别名集 | 节点 + 别名词典 | "Vanna-Volga 是什么" |
| **它在哪** | Mapping：术语 → 表/列 | `mapping`：概念/口径 → 数据字段/数据集/文档位置 | 边的 mapping 关系 + `data_field` 节点 | "波动率从哪个库哪一列取" |
| **它连着什么** | Relationship：表间 join | `relation`：因子—标的、指标—指标、方法—方法、概念—主题 | 边类型体系 | "动量因子暴露在哪些标的上" |
| **怎么算** | Metric：术语下的审核过的 SQL | `metric_spec`：口径定义（公式、单位、频率、复权、样本域、算例） | 口径节点 + 公式 + 可执行算例 | "Sharpe 用的是哪个无风险利率口径" |
| **从哪来** | Lineage：术语→源表源列，答案回带 SQL | `lineage`：concept ← claim ← evidence ← document/field ← snapshot | W3C PROV-O 链 + 版本指针 | "这条结论从哪篇研报哪张表来" |
| **能不能用** | Certification：专家认证、标注 reviewed | `certification`：认证状态（draft/reviewed/certified/disputed/deprecated） | 状态字段 + 认证事件流 + 仲裁队列 | "这个口径已通过谁的复核" |

**六问的强制完备性规则**：任一本体元素若不能回答"是什么/在哪/连着什么/怎么算/从哪来/能不能用"中的任意一问，必须降级为普通文档内容（chunk），不得升格为本体元素。这是防止本体膨胀、保证本体可用的核心闸门。

### 1.3 三线合一本体全景

```mermaid
flowchart LR
    subgraph ACADEMIC["学术概念线"]
        P[paper 文献] --> M[method 方法/模型]
        P --> T[theorem 定理/命题]
        P --> F[empirical_finding 实证发现]
        M --> TH[topic 主题]
    end
    subgraph MARKET["市场实体线"]
        FA[factor 因子] --> A[asset 标的]
        IND[concept 指标概念] --> FA
        SEC[sector 行业/板块]
    end
    subgraph CALIBER["数据口径线"]
        MS[metric_spec 指标口径] --> FLD[data_field 数据字段]
        MS --> SRC[data_source 数据源]
        MS --> TR[transformation 加工规则]
        FLD --> SRC
    end
    subgraph CLAIM["断言与证据"]
        C[claim 断言] --> P
        C --> F
        C --> MS
    end
    MS -.度量.-> IND
    FA -.包含.-> IND
    C -.证据.-> A
    M -.可用于.-> FA
```

三条线的**耦合点**是 claim 与 metric_spec：

- 学术线提供**方法与证据**："SABR 校准在某数据集上优于 Heston"是一条 claim，证据是论文 + 实证发现。
- 市场线提供**作用对象**："动量因子在 A 股中小盘暴露显著"是一条 claim，作用于资产域。
- 口径线提供**计算基础**："换手率 = 成交量 / 自由流通市值（20 日均值）"是 metric_spec，是许多 claim 的可复算前提。

**三线合一的判定规则（v1.1 修订，见 D11）**：市场侧知识能否进入可问答范围，按**查询类型**裁剪，而不再一刀切要求文献证据：

| 查询类 | 典型问法 | 必须能回答 | 可免于回答 |
|--------|---------|-----------|-----------|
| **Q1 数据查询** | "今天哪些标的触及 20 日布林下轨"、"近 60 日动量前 20" | 口径是什么 + 数据字段 + as-of 快照 | **免文献证据**（但口径必须存在且可复算） |
| **Q2 口径查询** | "换手率的标准算法是哪个口径"、"这个因子的定义版本" | 口径谱系 + 生效期 + 算例 | 免文献证据 |
| **Q3 证据/结论查询** | "动量因子在小盘股上的证据是否稳健" | claim + 证据定位 + 口径依赖 + 状态 | **不可免** |

- Q1/Q2 缺少口径定义时，**不得用模型参数里的知识补齐**，只能报缺口。
- Q3 缺少证据时，按 §2.7 的族规则汇报"证据条数与方向一致性"，而不是罗列零散论文。
- 同时属于 Q1/Q2 与 Q3 的问题（如"某因子的当前值与历史证据"），按**较高的证据要求**执行。

### 1.4 与 Auto Ontology 的差异与取舍

| 维度 | Auto Ontology | 本体系 | 取舍理由 |
|------|--------------|--------|---------|
| 核心对象 | 数据库表/列（结构化、已建模） | 文档 + 市场数据（半结构化、异构） | 我们必须自带"文档 → 结构化"的一段，等价于它的 ingestion 服务但对象是 PDF/MD/行情表 |
| 编译单元 | 一次 schema 编译 = 一份本体 | 需区分**本体编译**（概念/关系）与**语料编译**（claim/文档抽取） | 混在一起会让重编译代价随语料线性增长 |
| 推断链接 | 主要是表间 FK/junction 推断 | 额外有"同名指标跨源口径对齐""中英术语对齐" | 金融域的实体消歧是主战场，不是次要问题 |
| Metric | SQL 文本，可执行 | 金融口径表达式（公式 + 单位 + 频率 + 样本域 + 算例），需领域求值器 | SQL 不表达"年化方式""复权方式""剔除 ST"这类口径细节 |
| Certification | 专家在 UI 上逐元素确认 | 需分层认证：概念层（分析师）、口径层（数据负责人）、结论层（投研主管） | 不同角色的认证责任边界不同 |
| 回答链路 | retrieve → run_sql → submit | 术语/口径解析 → 证据检索 → 口径复算 → 证据链装配 → 冲突检查 → 带溯源回答 | 增加"冲突检查"与"证据链装配"两步 |
| 失败姿态 | 工具调用达上限则报告"数据答不了" | 同上，并强化：**冲突未决则并列呈现，不单选** | 金融研究里"给出唯一答案"比"数据答不了"更具误导性 |

### 1.5 体系数据流全景

```mermaid
flowchart TD
    subgraph S["L0 数据源"]
        S1["S1 学术<br/>%PAPER_ROOT% 论文库 · arXiv · CrossRef"]
        S2["S2 教学<br/>%TEXTBOOK_ROOT% 教材 · 讲义 · 内部笔记"]
        S3["S3 公开网络<br/>宏观 · 交易所披露 · 上市公司公告"]
        S4["S4 专业源（预留）<br/>Wind · iFinD · Choice"]
    end

    S1 & S2 & S3 & S4 --> REG["数据源注册表<br/>许可 / 敏感度 / 时效 SLA / 优先级"]
    REG --> CONN["Connector 协议<br/>discover · describe · fetch · normalize"]

    CONN --> RAW["L0 原始层<br/>内容寻址存储 + 快照号"]

    RAW --> PARSE["L1 解析<br/>Marker / PaddleOCR / PyMuPDF / MinerU"]
    PARSE --> NORM["L1 规范化<br/>文档模型 · 表格化 · 单位换算 · ID 规范"]
    NORM --> SEG["切分<br/>结构感知 + 表格 + 公式"]
    SEG --> EXT["L2 抽取打标<br/>LLM 结构化抽取 + 少样本注入 + 自检"]
    EXT --> CLAIM["claim 抽取<br/>陈述 + 证据 + 口径引用 + 有效期"]

    CLAIM --> DIS["消歧<br/>候选生成 → 约束过滤 → 打分融合"]
    DIS --> REVIEW["复核队列<br/>置信度阈值分流"]
    REVIEW --> FUSE["融合<br/>去重 · 合并 · 冲突标记 · 版本仲裁"]

    FUSE --> KG["L2 知识图谱<br/>本体 + claim + 血缘"]
    KG --> ONTO["L3 本体治理<br/>六问完备性 · 约束校验 · 认证"]
    KG --> IDX["索引层<br/>向量 + 结构化 + 全文"]
    KG --> VER["L7 版本<br/>本体版本 / 快照 / 发布"]

    ONTO --> SERVE["L4 服务<br/>口径查询 · 证据检索 · 因子检索 · 问答"]
    IDX --> SERVE
    VER --> SERVE
    SERVE --> FEEDBACK["反馈闭环<br/>纠错 → 规则沉淀 → 认证升级"]
    FEEDBACK --> FUSE

---

## 2. 本体与图谱模型

### 2.1 标识、命名与版本规范

**URI 命名空间**：`fin:{元素类型}:{命名域}:{局部标识}`，例如：

| 元素 | URI 示例 | 说明 |
|------|---------|------|
| 文献 | `fin:paper:arxiv:2301.00001` | arXiv id 为主键，未收录时用 hash |
| 概念 | `fin:concept:en:volatility_smile` | 英文规范短语 slug，与语言无关 |
| 口径 | `fin:metric_spec:volatility.close_to_close.252d.sma` | 口径由"对象+算法+窗口+变体"组成，天然可读可 diff |
| 标的 | `fin:asset:cn:600519.SH` | 市场前缀 + 代码 + 交易所后缀 |
| 因子 | `fin:factor:ff:size.2015` | 家族 + 名称 + 定义版本 |
| 数据字段 | `fin:field:cn.wind.ashare.trade_amt.1d` | 来源域 + 库 + 表 + 字段 + 频率 |
| 断言 | `fin:claim:sha256:9f2c...` | 内容哈希，不可变主键 |

**命名规范继承 %PAPER_ROOT% 的实践**：文献文件名统一为 `Author_Year_ShortTitle.pdf`（多作者用 `EtAl`，中文学位论文用 `中文名_年份_短标题`），但**文件名不是主键**——主键由 DOI/arXiv ID/SSRN ID/内容哈希决定。这样即使重命名、迁移目录，实体身份不变。

**ID 稳定性三原则**：

1. **主键不可变**：ID 一经分配永不重编，即使实体重命名、拆分、合并。
2. **ID 不含易变属性**：ID 中不得出现价格、市值、当前持仓数、版本号等随时间变化的值；这些进属性或版本字段。
3. **ID 不含展示名**：展示名（中文名、简称）进 `labels` 属性，可用别名词典映射回来；改名不影响引用。

**状态、版本、有效期三者分离**：`status`（draft/reviewed/certified/disputed/refuted/obsolete）表达**知识状态**；`version` 表达**记录修订序**；`valid_from/valid_to`（双时间）表达**业务有效期**。三者不可互相替代——把"某因子 2023 年改版"表达成 status=obsolete 是错的，它的状态没变，只是有效期截止了。

### 2.2 类目体系（三线合一）

沿用 %TEXTBOOK_ROOT% 的 LinkML 写法（class 带 is_a/description/layer，slot 带 domain/range/priority），但类目按投研域重构。

**学术概念线**

| 类目 | 说明 | layer | 关键属性 |
|------|------|-------|---------|
| `paper` | 文献（期刊/预印本/工作论文/学位论文） | primary | title, authors[], year, venue, doi, arxiv_id, ssrn_id, abstract, source_ref |
| `author` | 作者 | primary | name, name_en, institution, scholar_id |
| `method` | 方法/模型/算法（如 Heston、SABR、Deep Hedging） | primary | name, family, formal_definition, assumptions, inputs, outputs |
| `theorem` | 定理/命题/引理 | primary | statement, statement_latex, assumptions, proof_ref |
| `formula` | 公式 | secondary | latex, variables{}, interpretation |
| `empirical_finding` | 实证发现/经济显著性结果 | primary | description, effect_size, significance, sample, period, robustness_note |
| `dataset` | 数据集（OptionMetrics、CRSP、CSMAR 等） | primary | name, provider, coverage, frequency, granularity, access |
| `topic` | 主题（波动率建模、因子择时…） | secondary | name, parent_topic, description |
| `textbook_chapter` | 教材章节/讲义 | primary | source_ref, chapter, difficulty |

**市场实体线**

| 类目 | 说明 | layer | 关键属性 |
|------|------|-------|---------|
| `asset` | 标的（股票、期货、基金、债券） | primary | ticker, market, currency, sector, listed_date, instrument_type |
| `factor` | 因子 | primary | name, family, definition_ref, decay, rebalance_freq, universe, data_ref |
| `sector` | 行业/板块（层级） | secondary | name, level, parent_sector |
| `benchmark` | 基准（指数） | primary | code, name, region, return_type |
| `strategy` | 策略/组合构造 | primary | name, objective, constraint_ref, universe |
| `corporate_action` | 公司行动（拆股、分红、停复牌、退市、更名） | primary | action_type, ratio, announced_at, effective_at, source_ref, valid_from, valid_to |
| `constituent_change` | 指数成分变更 | primary | index_code, asset, action(add/remove), announced_at, effective_at, source_ref |

**标的属性改为区间有效（v1.2 新增，见 V1.1-08）**：asset 的 ticker、名称、行业、上市状态等**不是单值**，而是带 `[valid_from, valid_to]` 的区间；当前值由区间查询得出。拆分、并购、更名、退市因此不会丢失历史状态。公司行动与指数成分变更各自建模为 `corporate_action` / `constituent_change`，并强制区分 `announced_at`（可知时点）与 `effective_at`（生效时点），与 §3.8 的 PIT 纪律一致。

**数据口径线**

| 类目 | 说明 | layer | 关键属性 |
|------|------|-------|---------|
| `metric_spec` | 指标口径（计算契约） | primary | formula, unit, frequency, universe, adjustment, calendar, version, evaluator_ref |
| `data_field` | 数据字段（原始落库列） | primary | provider, dataset, field_name, dtype, unit, as_of, source_id |
| `data_source` | 数据源 | primary | name, provider, tier, license, sensitivity, freshness_sla, priority |
| `transformation` | 加工规则（复权、标准化、极值处理） | secondary | rule_expr, params, applies_to |
| `snapshot` | 数据快照 | secondary | as_of, content_hash, version |

**治理与断言线**

| 类目 | 说明 | layer | 关键属性 |
|------|------|-------|---------|
| `claim` | 断言（知识单元） | primary | 见 §2.4 |
| `certification` | 认证记录 | secondary | target_id, level, reviewer, decision, timestamp, note |
| `dispute` | 争议/仲裁案 | secondary | claim_ids[], status, resolution, resolver |
| `conflict_case` | 冲突实例 | secondary | kind (semantic/fact/version), member_ids[], resolution |

`**外部对齐层与本地扩展层（v1.2 新增，见 V1.1-05）**`

v1.1 的类目体系全部自拟。v1.2 改为两层：**外部对齐层**直接引用金融业已有的公开本体与抽取基准，**本地扩展层**承载本体系特有的研究线、断言线、口径线与治理线。

| 层 | 内容 | 权威来源 | 变更规则 |
|----|------|---------|---------|
| **外部对齐层** | 金融业务实体与关系（法律实体、证券、贷款、衍生品等） | FIBO（EDM Council 维护、季度发布；原 OMG FIBO v1 已进入 RFR） | 跟随上游版本，本地只做映射与裁剪，不改上游语义 |
| **外部对齐层** | 金融实体/关系的抽取分类法（13 类实体、18 类关系） | FIRE 数据集（NAACL 2024 Findings） | 作为学术线抽取的覆盖度与边界校验基线 |
| **本地扩展层** | 研究线（paper / method / theorem / empirical_finding / dataset / topic）、断言线（claim / claim_family）、口径线（metric_spec / data_field / transformation）、治理线（certification / dispute） | 本方案 | 变更须走本体 SemVer 与门禁 |

**与 FIBO 的域级映射（v1.6 落地，P-012；锚点：A-35 十域枚举 + A-37 域名行）**：

> 粒度声明：本表映射到 FIBO **域级**（官方仓 README 目录表的 10 个域）；组件/类级映射属另一粒度（参照假设区 H-13 的字段级面），不在本表范围。`M-xx` 为映射行号（供机械核验定位）。状态词表（封闭三值）：`映射`（建立 `external_ref`）/ `借用标签`（业务名词借用上游、语义本地定义）/ `无对应`（本地扩展层）。本地类目全集 = §2.2 四线类目表 25 类，逐类恰一行。

| 行 | 本地类目 | 线 | FIBO 域 | 状态 | 依据 / 说明 |
|----|---------|----|---------|------|------------|
| M-01 | asset | 市场实体 | SEC | 映射 | 证券概念域；发行法人语义经 BE；只建 `external_ref`，不复制上游类目 |
| M-02 | factor | 市场实体 | — | 无对应 | 研究产物，非业务实体（十域无因子域，A-35） |
| M-03 | sector | 市场实体 | — | 无对应 | **修正初稿**：十域无行业分类域（IND 为 Indices and Indicators，非行业——A-37）；行业词表留本地扩展层 |
| M-04 | benchmark | 市场实体 | IND | 映射 | Indices and Indicators（A-37） |
| M-05 | strategy | 市场实体 | — | 无对应 | 研究产物 |
| M-06 | corporate_action | 市场实体 | CAE | 映射 | Corporate Actions and Events（A-37）；announced/effective 双时点与 §3.8 一致 |
| M-07 | constituent_change | 市场实体 | CAE | 映射 | 成分变更属事件族；指数本体经 IND |
| M-08 | paper | 学术概念 | — | 无对应 | FIBO 不覆盖研究线（B8 / A-35） |
| M-09 | author | 学术概念 | — | 无对应 | 同上 |
| M-10 | method | 学术概念 | — | 无对应 | 同上 |
| M-11 | theorem | 学术概念 | — | 无对应 | 同上 |
| M-12 | formula | 学术概念 | — | 无对应 | 同上 |
| M-13 | empirical_finding | 学术概念 | — | 无对应 | 同上 |
| M-14 | dataset | 学术概念 | — | 无对应 | 同上 |
| M-15 | topic | 学术概念 | — | 无对应 | 同上 |
| M-16 | textbook_chapter | 学术概念 | — | 无对应 | 同上 |
| M-17 | metric_spec | 数据口径 | MD | 借用标签 | 市场数据概念域；口径语义本地定义（承初稿「部分指标族」方向，经域级锚点收敛为 MD） |
| M-18 | data_field | 数据口径 | MD | 借用标签 | 字段命名借用市场数据词汇 |
| M-19 | data_source | 数据口径 | — | 无对应 | 治理登记概念，十域无对应 |
| M-20 | transformation | 数据口径 | — | 无对应 | 本仓加工机制 |
| M-21 | snapshot | 数据口径 | — | 无对应 | 本仓机制 |
| M-22 | claim | 治理断言 | — | 无对应 | 本地扩展层（claim_family 见 §2.7，随 claim 同判） |
| M-23 | certification | 治理断言 | — | 无对应 | 本地扩展层 |
| M-24 | dispute | 治理断言 | — | 无对应 | 本地扩展层 |
| M-25 | conflict_case | 治理断言 | — | 无对应 | 本地扩展层 |

状态计数：`映射` 4（M-01/04/06/07）+ `借用标签` 2（M-17/18）+ `无对应` 19 = 25。

**与 FIRE 抽取分类法的类型级映射（v1.6 落地，P-012；锚点：A-36 官方仓 `fire_types.json` 枚举）**：

> 粒度声明（承 v1.2 对齐原则）：FIRE 是句子级抽取基准、本方案是图谱级本体——映射目的为**覆盖度与边界校验**（是否漏抽某类实体、是否把两类混为一谈），**不替换**本地类目定义。`E-xx` = 实体映射行、`X-xx` = 关系映射行；类型拼写依官方仓 `fire_types.json`（A-36）。状态词表（封闭三值）：`映射` / `属性化承载`（本地以属性或既有类目承载，非独立关系）/ `仅边界校验`。

| 行 | FIRE 实体 | 本地对应 | 状态 | 说明 |
|----|----------|---------|------|------|
| E-01 | Action | corporate_action / constituent_change | 映射 | 行动事件类；具体动作由 X-01/03/04 细化 |
| E-02 | BusinessUnit | — | 仅边界校验 | 本地无组织单元类目 |
| E-03 | Company | asset | 映射 | 上市标的-发行人合一视角；非上市法人不在建模范围 |
| E-04 | Date | — | 仅边界校验 | 时点由 §3.8 as_of 纪律与属性承载，非实体 |
| E-05 | Designation | — | 仅边界校验 | 职位头衔非本体类目 |
| E-06 | FinancialEntity | asset | 映射 | 宽语义金融工具/资金——边界校验重点（防与 Company 混淆） |
| E-07 | GeopoliticalEntity | — | 仅边界校验 | — |
| E-08 | Location | — | 仅边界校验 | — |
| E-09 | Money | — | 仅边界校验 | 数值由 metric_spec 取值域承载 |
| E-10 | Person | — | 仅边界校验 | 本地 author 为学术作者，与公司人物不同类 |
| E-11 | Product | — | 仅边界校验 | 基金产品可入 asset，但 FIRE 语义为商品/服务产品，不强制映射 |
| E-12 | Quantity | — | 仅边界校验 | 同 Money |
| E-13 | Sector | sector | 映射 | 语义一致（经济板块归属） |

| 行 | FIRE 关系 | 本地对应 | 状态 | 说明 |
|----|----------|---------|------|------|
| X-01 | ActionBuy | corporate_action（action_type=收购） | 映射 | announced/effective 分离与 §3.8 一致 |
| X-02 | Actionin | corporate_action 时点属性 | 属性化承载 | 生效/发生时点 |
| X-03 | ActionMerge | corporate_action（action_type=合并） | 映射 | — |
| X-04 | ActionSell | corporate_action（action_type=出售/剥离） | 映射 | — |
| X-05 | Actionto | corporate_action 作用对象 | 属性化承载 | — |
| X-06 | Constituentof | constituent_change | 映射 | 成分归属态由成分变更事件承载（事件化） |
| X-07 | Designation | — | 仅边界校验 | — |
| X-08 | Employeeof | — | 仅边界校验 | 本地无雇佣关系 |
| X-09 | Locatedin | — | 仅边界校验 | — |
| X-10 | Productof | — | 仅边界校验 | — |
| X-11 | Propertyof | — | 仅边界校验 | 泛化归属；本地以 evidence 溯源与 claim 关系承载，语义不同 |
| X-12 | Quantity | — | 仅边界校验 | — |
| X-13 | Sector | instance_of（asset → sector） | 映射 | §2.3 |
| X-14 | Subsidiaryof | — | 仅边界校验 | 本地无公司树；派生需求走 corporate_action |
| X-15 | Value | metric_spec / claim 取值域 | 属性化承载 | 数值断言绑定口径 |
| X-16 | ValueChangeDecreaseby | 同 X-15 | 属性化承载 | 时点敏感（as_of） |
| X-17 | ValueChangeIncreaseby | 同 X-15 | 属性化承载 | — |
| X-18 | Valuein | metric_spec 频率/时窗属性 | 属性化承载 | — |

状态计数：实体——`映射` 4（E-01/03/06/13）+ `仅边界校验` 9 = 13；关系——`映射` 5（X-01/03/04/06/13）+ `属性化承载` 6（X-02/05/15/16/17/18）+ `仅边界校验` 7 = 18。

**机械核验协议（P-012 验收标准「映射表可机械核验」的承载；E1 可重放——Python 3.10+，与本仓校验器同运行时，仓根执行；期望读数：4 行全 PASS，2026-12-25 实测通过）**：

```python
import re
from collections import Counter
d = open('spec/finance2kg-knowledge-engineering/DESIGN.md', encoding='utf-8').read()
seg = re.search(r'\*\*学术概念线\*\*(.*?)\*\*外部对齐层', d, re.S).group(1)
cls = sorted(set(re.findall(r'(?m)^\| `([a-z_]+)` \|', seg)))
mrows = re.findall(r'(?m)^\| M-\d\d \|.*$', d)
mcls = sorted(set(r.split('|')[2].strip() for r in mrows))
print('PASS ①' if (len(cls)==25 and len(mcls)==25 and cls==mcls) else 'FAIL ①')
dom = {'BE','BP','CAE','DER','FBC','FND','IND','LOAN','MD','SEC','—'}
st = {'映射','借用标签','无对应'}
bad = [r for r in mrows if r.split('|')[4].strip() not in dom or r.split('|')[5].strip() not in st]
print('PASS ②' if not bad else 'FAIL ②')
erows = re.findall(r'(?m)^\| E-\d\d \|.*$', d); xrows = re.findall(r'(?m)^\| X-\d\d \|.*$', d)
st2 = {'映射','属性化承载','仅边界校验'}
bad2 = [r for r in erows+xrows if r.split('|')[4].strip() not in st2]
eu = len(set(r.split('|')[2].strip() for r in erows)); zu = len(set(r.split('|')[2].strip() for r in xrows))
print('PASS ③' if (len(erows)==13 and len(xrows)==18 and eu==13 and zu==18 and not bad2) else 'FAIL ③')
mc = Counter(r.split('|')[5].strip() for r in mrows)
print('PASS ④' if (mc['映射']==4 and mc['借用标签']==2 and mc['无对应']==19) else 'FAIL ④')
```

> 判读规则：4 行全 PASS ⇒ 映射表与类目体系一致；任一 FAIL ⇒ 类目体系或映射表变更后未同步，禁止发布（进 §7.2 版本门禁）。外部锚点侧（FIBO 十域、FIRE 13+18 枚举与官方源的一致性）由 RESEARCH A-35 / A-36 / A-37 承载，属 E2 取证面，不在本协议内。

**纪律**：① 外部对齐层只引用不修改，上游发布新版时由映射表驱动本地增量；② 任何新增类目必须先说明"FIBO/FIRE 是否已有对应"，已有则映射，无则才进本地扩展层并记录偏离理由；③ 映射表进入版本控制，与本体版本同序发布（§7.2）；**v1.6 起映射表由上方机械核验协议全量复核（P-012）**。

**层（layer）的含义**：primary = 可被直接引用、可独立回答问题的实体；secondary = 组织性/中间性实体（主题、行业、快照、认证记录）。降级规则：任何 secondary 实体若要升为 primary，必须通过六问完备性检查。

### 2.3 关系类型体系

关系（slot）设计遵循 %TEXTBOOK_ROOT% 约定：domain/range 约束 + priority（数值越高越核心）+ multivalued 标记。

| 关系 | source → target | 语义 | domain | range | priority |
|------|----------------|------|--------|-------|----------|
| `authored_by` | paper → author | 作者 | paper | author | 3 |
| `proposes_method` | paper → method | 提出方法 | paper | method | 3 |
| `uses_method` | paper → method | 使用方法 | paper | method | 2 |
| `extends` | method → method | 扩展/改进 | method | method | 3 |
| `generalizes` | method → method | 一般化 | method | method | 2 |
| `specializes` | method → method | 特化 | method | method | 2 |
| `cites` | paper → paper | 引用 | paper | paper | 2 |
| `verifies` | paper → empirical_finding | 实证验证 | paper | empirical_finding | 3 |
| `contradicts` | empirical_finding → empirical_finding | 实证矛盾 | empirical_finding | empirical_finding | 3 |
| `replicates` | empirical_finding → empirical_finding | 复现 | empirical_finding | empirical_finding | 2 |
| `uses_dataset` | paper → dataset | 使用数据集 | paper | dataset | 2 |
| `applies_to` | method → topic | 方法所属主题 | method | topic | 1 |
| `part_of_topic` | paper → topic | 文献归属主题 | paper | topic | 1 |
| `measures` | factor → concept | 因子度量指标 | factor | concept | 3 |
| `exposed_to` | factor → asset | 因子对标的的暴露 | factor | asset | 3 |
| `applies_to_factor` | factor → asset | 因子适用范围 | factor | asset | 2 |
| `computed_from` | metric_spec → data_field | 口径取自字段 | metric_spec | data_field | 3 |
| `sourced_from` | metric_spec → data_source | 口径的数据来源 | metric_spec | data_source | 3 |
| `applies_transformation` | metric_spec → transformation | 口径使用的加工规则 | metric_spec | transformation | 2 |
| `measured_by` | concept → metric_spec | 概念由哪些口径度量 | concept | metric_spec | 3 |
| `has_variant` | metric_spec → metric_spec | 口径变体（年化与否等） | metric_spec | metric_spec | 2 |
| `supersedes` | metric_spec → metric_spec | 口径升级 | metric_spec | metric_spec | 3 |
| `evidenced_by` | claim → paper/finding/dataset | 断言的证据 | claim | any | 3 |
| `refines` | claim → claim | 结论细化 | claim | claim | 2 |
| `conflicts_with` | claim → claim | 结论冲突 | claim | claim | 3 |
| `obsoletes` | claim → claim | 结论被取代 | claim | claim | 3 |
| `depends_on` | claim → metric_spec | 断言依赖某口径 | claim | metric_spec | 3 |
| `measures_entity` | claim → asset | 断言作用对象 | claim | asset | 2 |
| `aliases` | concept → concept | 同义（SKOS） | concept | concept | 2 |
| `instance_of` | asset → sector | 归属 | asset | sector | 1 |
| `calibrated_on` | method → dataset | 校准所用数据 | method | dataset | 2 |
| `certified_by` | any → certification | 认证记录 | any | certification | 1 |

`**关系类型的外部对齐（v1.2 新增，见 V1.1-05）**`

| 关系 | FIBO 域级对应 | 状态 | 说明 |
|------|--------------|------|------|
| `authored_by` | — | 无对应 | 研究线专属（域级核验：十域无文献-作者关系，A-35 / A-37）；初稿所称「业务实体—参与方」方向语义不同，维持不映射 |
| `computed_from` / `sourced_from` | — | 无对应 | **修正初稿**：十域无数据溯源域（A-37）；MD 为市场数据概念域而非溯源关系域——初稿所称「数据溯源关系族」未在域级证实，组件级复核后再议（参照 H-13 粒度面） |
| `instance_of` | FND | 映射 | 分类从属/子类关系由 Foundations 域承载（A-37）；方向一致，建立 `external_ref` |
| `proposes_method` / `extends` / `cites` | — | 无对应 | 研究线专属，留在本地扩展层 |

新增关系类型时同样须先查外部对应，流程同 §2.2 的纪律三条。

**双向边策略**：不存储反向边，靠图查询层按 domain/range 自动生成反向查询。理由：%PAPER_ROOT% 的 10 条边全部单向存储，反向遍历靠索引，避免一致性问题——proposes_method 与 uses_method 的反向若各存一份，容易出现"哪些论文用了 Heston"漏召回。

**关系可逆性判据**：supersedes/obsoletes/conflicts_with/contradicts 天然有方向；cites 天然有方向；aliases 天然对称；measured_by 需注意方向（概念→口径，反向为"该口径度量哪些概念"，允许反向但查询层需标注多对多。

### 2.4 claim：知识的一等公民

claim 是本体系与通用 KG 最大的结构差异。普通 KG 的最小单元是 node+edge；本体系的最小单元是**带证据与口径的陈述单元**。

```yaml
# claim 数据契约（示意）
claim_id: fin:claim:sha256:9f2c1d...
statement: "Heston 模型在 1993 年给出了欧式期权价格的闭式解"
claim_type: theorem            # definition | theorem | empirical | heuristic | forecast | interpretation | null_result
claim_family_id: null            # 证据综合层的假设族 ID（见 §2.7）；单条孤证可为 null
subject: fin:method:en:heston_model
predicate: provides_closed_form_for
object: fin:concept:en:european_option_pricing
scope:                          # 适用范围，缺一不可
  universe: "无股息、连续扩散标的"
  horizon: "静态期限"
  regime: "无跳跃"
evidence:                       # 证据集合，可多源
  - ref: fin:paper:doi:10.2307/2328115
    type: paper
    locator: "p.1087, Thm.3"     # 精确到页/定理号
    stance: supports
  - ref: fin:empirical_finding:sha256:...
    type: finding
    stance: supports
metric_ref: []                   # 依赖的指标口径 ID（如涉及波动率口径则必填）
effect:                          # 实证类 claim 必填（§2.7 证据综合层）
  value: null                    # 效应量原值
  metric: null                   # 效应量单位（bps / IC / t 值等）
  direction: null                # 正 / 负 / 零
  significance: null             # 显著水平或统计量
  sample: null                   # 样本区间
  regime: null                   # 适用市场状态
null_result: false               # true = "已检验但无效应"，不得与"未报告"混同
as_of_semantics: business_valid  # business_valid | known_at（见 §3.8）
valid_from: 1993-01-01
valid_to: null                   # null = 至今有效
confidence: 0.95                 # 0-1，证据强度与抽取置信度的合成
status: certified                # draft | reviewed | certified | disputed | refuted | obsolete
conflicts_with: [fin:claim:sha256:...]
created_at: 2026-07-21T10:22:00Z
updated_at: 2026-11-03T08:41:00Z
version: 3
```

**claim 生命周期**

```mermaid
stateDiagram-v2
    [*] --> draft: 抽取产生
    draft --> reviewed: 分析师复核通过
    draft --> disputed: 发现冲突
    reviewed --> certified: 专家认证（口径/结论分层）
    certified --> disputed: 新证据冲突
    disputed --> certified: 仲裁支持原结论
    disputed --> refuted: 仲裁支持对立结论
    certified --> obsolete: 被更优结论取代（有效期失效）
    refuted --> [*]
    obsolete --> [*]
```

**关键约束**：

- status=certified 的 claim 若存在未决的 conflicts_with 指向，回答时必须并列呈现两者与各自证据，禁止只输出一个。
- status=certified 但 valid_to 已过期的 claim，检索时降权且必须标注"该结论仅在其有效期内成立"。
- empirical 类 claim 未通过 depends_on 关联口径的，不得进入数值问答通道。

### 2.5 别名、同义词与跨语言对齐

沿用 %PAPER_ROOT% 的 concept_alias_map.json 思路，但升级为带类型与置信度的结构化词表：

```yaml
- canonical_id: fin:concept:en:volatility_smile
  zh: 波动率微笑
  aliases:
    - text: 波动率微笑曲线
      lang: zh
      type: exactMatch
      confidence: 1.0
    - text: vol smile
      lang: en
      type: closeMatch
      confidence: 0.9
    - text: 隐含波动率微笑
      lang: zh
      type: narrowMatch
      confidence: 0.85
  disambiguation_note: "与 equity risk premium（股权风险溢价）同名异义，需按 context 域判定"
  domain_hints: [option, volatility]
```

**SKOS 关系映射**：exactMatch（完全同义，可直接合并）/ closeMatch（近义，需人工确认）/ broadMatch 与 narrowMatch（上下位，构建 is_a 层级）/ relatedMatch（关联，不合并）。

**跨语言对齐规则**（承接 %PAPER_ROOT% 的中英论文概念合并问题）：

1. **ID 用英文 canonical slug**，中文名进 labels.zh，保证跨语言查询命中同一实体。
2. **对齐不由 embedding 自动决定**：BGE-M3 向量相似度只用于候选召回，最终归并必须命中别名词典或通过显式 LLM/人工判定，避免"中国平安"与"平安银行"这类高相似误并。
3. **同名异义必须标注**：金融术语大量同名异义（premium 风险溢价 vs 期权权利金；volatility 波动率 vs 交易量；forward 远期 vs 前瞻指引）。别名词典强制包含 disambiguation_note 与 domain_hints，消歧时强制使用。

### 2.6 本体表达、导出与版本

**主表达格式**：LinkML 风格 YAML（与 %TEXTBOOK_ROOT% 的 math_kg_schema.yaml 同构，保证工程可迁移），每条 slot 必填 domain/range/priority，每条 class 必填 layer。

**导出目标矩阵**：

| 目标 | 用途 | 备注 |
|------|------|------|
| RDF/Turtle + OWL | 推理、SHACL 校验、与外部语义网互联 | 本体层 |
| JSON-LD | 服务层 API | 实体层 |
| Apache Ossie YAML（**incubating**） | 语义模型互操作（Auto Ontology 采用；Ossie 侧提供 Auto Ontology 转换器） | 本体层导出目标 |
| Cypher / GraphML | Neo4j、FalkorDB 导入 | 图层 |
| CSV / Parquet | 批量分析、人工审查 | 三线各一张宽表 |
| Markdown（Obsidian Vault） | 人工阅读与双向链接 | 承接 %PAPER_ROOT% 交付形态 |

**本体版本 SemVer 规则**：

| 变更 | 版本位 | 示例 |
|------|-------|------|
| 描述修订、新增别名、补充证据 | patch | v1.3.0 → v1.3.1 |
| 新增类目、新增关系类型、新增 topic | minor | v1.3.1 → v1.4.0 |
| 调整 domain/range、删除类目/关系、口径语义变更 | major | v1.4.0 → v2.0.0 |
| 口径升级（如同比→滚动） | major（该 metric_spec 自身版本 +1） | |

口径类变更必须 major，因为它会改变历史数值；这是"升 major 但不改 API"的唯一场景，需在变更日志中单列。

### 2.7 证据综合层：claim family 与证据强度（v1.1 新增，见 D10）

问题：只存单条 claim，知识库会**系统性高估**——因为只有显著结果会被写进论文，而"未检验"与"检验后无效应"在纯 claim 模型里没有区别。本节规定证据如何被聚合为可回答的结论。

**claim family（假设族）**：同一假设的多条 claim 归为一族，族 ID 由 `(subject, predicate)` 归一生成。

```yaml
family_id: fin:family:size_premium_cn
hypothesis: "中国市场小市值组合相对大市值组合存在长期超额收益"
members: [fin:claim:..., fin:claim:...]     # 含支持、反对与零效应成员
direction_consistency: 0.83                 # 方向一致的比例
evidence_count: 12                          # 有效成员数（certified/reviewed 且非 obsolete）
significance_consistency: 0.75              # 显著方向一致的比例
heterogeneity_flag: true                    # 样本/时期差异大，需提示
publication_bias_flag: possible             # 发表偏差警示（结论强度 ≠ 证据强度）
evidence_grade: B                           # A/B/C/D 派生等级（见下表）
family_status: contested                    # consensus | contested | refuted | insufficient
```

**族级证据等级**（设计建议值，须由 gold set 校准后固化）：

| 等级 | 判据 |
|------|------|
| A | 成员数 ≥ 8，方向一致率 ≥ 0.8，且至少 2 个独立数据集、跨时期复现 |
| B | 成员数 ≥ 4，方向一致率 ≥ 0.6，跨样本或跨方法复现 |
| C | 成员数 ≥ 2，方向一致率 ≥ 0.5，或存在显著异质性 |
| D | 成员数 < 2，或证据方向不一致，或正效应成员与零效应成员并存 |

**三条硬规则**：

1. **null result 一等公民**：claim_type 增加 `null_result`，`null_result=true` 表示"已检验但未发现效应"。**"未报告"必须记为未报告，不得记为零效应**——两者混淆会人为抬高结论强度。
2. **族级结论不得由单条 claim 冒充**：Q3 类查询命中 family 时必须给出族级汇总（成员数、方向一致率、异质性、发表偏差警示），不得只摘录最支持的一条。
3. **族级结论可被推翻**：新增成员（含零效应）必须触发 family 重算，并更新族级 `evidence_grade`；族级变更写入 §7.3 变更日志。

**与冲突检测的关系**：族内成员若方向相反，属于**族内异质性**（`heterogeneity_flag`），不自动升级为 §5.5 的"结论冲突"；只有当两条 claim 针对同一 `(subject, predicate, object, scope)` 给出**互斥的断言**（如"有效"vs"无效"）时，才建 `conflicts_with` 边。归并与冲突检测的先后顺序见 §5.3～§5.5。

**回答层**：Q3 类回答的标准形态为"族级结论 + 关键成员（各带 locator）+ 异质性与发表偏差提示 + 口径依赖"，而不是逐条罗列。


### 2.8 口径表达式与求值语义（v1.2 新增，见 V1.1-09）

"可复算"必须有可执行的表达与确定的语义，否则同一口径由不同实现仍会得到不同数值——这正是 §0.1 承诺要消灭的口径漂移。

**口径表达式 DSL**：类型化的受限表达式，非通用程序设计语言。

| 元素 | 说明 | 示例 |
|------|------|------|
| 标识符 | 绑定到 data_field 或参数 | `close`, `free_float_mv` |
| 算子 | 算术、比较、逻辑 | `+ - * /`, `>`, `and` |
| 窗口函数 | 滚动统计，带显式窗口与边界 | `mean(x, 20)`, `std(x, 252)` |
| 变换 | 复权、对数、标准化、极值处理 | `log(x)`, `winsorize(x, 0.01)` |
| 单位 | 每个表达式必须标注单位，不允许裸数值 | `amount / cny` |

**求值语义约定（八条）**：

1. **缺失值**：字段缺失 → 结果为 `null`（不是 0、不跳过）；需要跳过的场景必须显式声明 `skip_missing: true`。
2. **零方差**：分母为 0 或方差为 0 → 结果为 `null`，不返回 inf。
3. **窗口不足**：窗口内有效样本数 < `min_periods` → 结果为 `null`。
4. **极值处理顺序**：缺失 → 复权 → 极值处理 → 窗口统计 → 标准化；顺序写入口径属性 `pipeline_order`，不可由实现自行决定。
5. **频率与日历**：日频指标必须声明交易日历；跨日历混算被 G2 结构门禁拒绝。
6. **年化约定**：年化因子必须显式声明（252 交易日 / 365 自然日 / 12 月），不设默认值。
7. **单位换算**：换算表随口径版本发布，换算规则落成 `transformation` 节点。
8. **精度**：中间结果保留双精度；对外输出的舍入规则写入口径属性 `rounding`。

**基准算例（每个 metric_spec 必附）**：

```yaml
metric_spec_id: fin:metric_spec:volatility.close_to_close.252d.sma
expression: "std(log(close / lag(close, 1)), 252)"
unit: ratio
frequency: daily
calendar: XSHG
pipeline_order: [missing_check, adjust, winsorize, window, standardize]
min_periods: 252
baseline_example:
  input_series: {ref: "fin:test:fixture:cn600519_2020", as_of: 2020-12-31}
  expected_output: {value: 0.3127, tolerance: 1e-6}
```

**基准向量集（golden vectors，P-013 落地，v1.7）**：上方 `baseline_example` 为**格式示意**——`input_series` 引用的是实现期 fixture 注册位（`fin:test:fixture:*`），本仓不实跑，该占位值不作回归判据。P-013 把「可复算」从语义落成**回归向量**：下方 12 个向量（GV-01~GV-12）**自包含**（输入序列显式列出，或由确定性生成协议给出），期望值由纯标准库 Python 3.10+（与本仓三校验器同运行时）**实算登记、非手填**。每向量标注覆盖的 DSL 元素与求值语义条款（S1 缺失值 / S2 零方差 / S3 窗口不足 / S4 处理顺序 / S5 频率日历 / S6 年化 / S7 单位换算 / S8 精度舍入）；**S5（跨日历混算拒绝）由 G2 结构门禁承载，不在求值向量面**——全部向量的 `calendar` 均显式声明。

**本向量集对求值语义的三处补全性裁决**（golden vector 的任务即把语义歧义钉住）：

1. **`std` 自由度钉住 `ddof=1`**（样本标准差，波动率惯例）；口径未声明 `ddof` 时**不得求值**——与语义 6「年化因子不设默认值」同构：歧义参数无默认，缺声明即违规。
2. **`winsorize(x, p)` 的分位阈值随口径版本显式发布**（`winsorize_quantiles` 数值表，落成 transformation 节点），求值时逐点与阈值比较裁剪，**不得在求值时用全样本分位数**——后者违反 Point-in-Time 纪律（§3.8，使用了未来数据）。
3. **方差为 0 时 `std` 输出 `null`**（语义 2 字面化）：零方差的波动率无信息量，`0` 与「不可计算」在下游不可区分，故取 `null`。

```golden-vectors
[
  {"id": "GV-01",
   "metric_spec_id": "fin:metric_spec:return.simple.close.1d",
   "scenario": "normal",
   "expression": "close / lag(close, 1) - 1",
   "unit": "ratio", "frequency": "daily", "calendar": "XSHG",
   "dates": ["2020-01-02", "2020-01-03", "2020-01-06", "2020-01-07", "2020-01-08"],
   "pipeline_order": ["missing_check"],
   "covers": ["identifier", "operator", "lag", "S1"],
   "input": {"close": [10.0, 10.5, 11.55, 12.155, 11.0]},
   "expected": {"length": 5, "null_count": 1, "tolerance": 1e-12,
     "last": -0.09502262443438914,
     "series": [null, 0.050000000000000044, 0.10000000000000009, 0.052380952380952195, -0.09502262443438914]}},
  {"id": "GV-02",
   "metric_spec_id": "fin:metric_spec:return.log.close.1d",
   "scenario": "normal",
   "expression": "log(close / lag(close, 1))",
   "unit": "ratio", "frequency": "daily", "calendar": "XSHG",
   "dates": ["2020-01-02", "2020-01-03", "2020-01-06", "2020-01-07", "2020-01-08"],
   "pipeline_order": ["missing_check"],
   "covers": ["log", "lag", "S1"],
   "input": {"close": [10.0, 10.5, 11.55, 12.155, 11.0]},
   "expected": {"length": 5, "null_count": 1, "tolerance": 1e-12,
     "last": -0.09984533496971613,
     "series": [null, 0.04879016416943204, 0.09531017980432493, 0.05105517080028396, -0.09984533496971613]}},
  {"id": "GV-03",
   "metric_spec_id": "fin:metric_spec:return.mean.3d.sma",
   "scenario": "normal",
   "expression": "mean(close / lag(close, 1) - 1, 3)",
   "unit": "ratio", "frequency": "daily", "calendar": "XSHG",
   "dates": ["2020-01-02", "2020-01-03", "2020-01-06", "2020-01-07", "2020-01-08"],
   "pipeline_order": ["missing_check", "window"],
   "min_periods": 3,
   "covers": ["mean", "lag", "S3"],
   "input": {"close": [10.0, 10.5, 11.55, 12.155, 11.0]},
   "expected": {"length": 5, "null_count": 3, "tolerance": 1e-12,
     "last": 0.019119442648854384,
     "series": [null, null, null, 0.06746031746031744, 0.019119442648854384]}},
  {"id": "GV-04",
   "metric_spec_id": "fin:metric_spec:volatility.close_to_close.5d.sma",
   "scenario": "window-insufficient",
   "expression": "std(log(close / lag(close, 1)), 5)",
   "unit": "ratio", "frequency": "daily", "calendar": "XSHG",
   "dates": ["2020-01-02", "2020-01-03", "2020-01-06", "2020-01-07", "2020-01-08"],
   "pipeline_order": ["missing_check", "window"],
   "min_periods": 5,
   "covers": ["std", "log", "S3"],
   "input": {"close": [10.0, 10.5, 11.55, 12.155, 11.0]},
   "expected": {"length": 5, "null_count": 5,
     "last": null,
     "series": [null, null, null, null, null]}},
  {"id": "GV-05",
   "metric_spec_id": "fin:metric_spec:volatility.close_to_close.5d.sma",
   "scenario": "normal",
   "expression": "std(log(close / lag(close, 1)), 5)",
   "unit": "ratio", "frequency": "daily", "calendar": "XSHG",
   "dates": ["2020-01-02", "2020-01-03", "2020-01-06", "2020-01-07", "2020-01-08", "2020-01-09"],
   "pipeline_order": ["missing_check", "window"],
   "min_periods": 5,
   "covers": ["std", "ddof-1", "S3"],
   "input": {"close": [10.0, 10.5, 11.55, 12.155, 11.0, 12.1]},
   "expected": {"length": 6, "null_count": 5, "tolerance": 1e-12,
     "last": 0.08040061870026313,
     "series": [null, null, null, null, null, 0.08040061870026313]}},
  {"id": "GV-06",
   "metric_spec_id": "fin:metric_spec:volatility.close_to_close.5d.sma",
   "scenario": "zero-variance",
   "expression": "std(log(close / lag(close, 1)), 5)",
   "unit": "ratio", "frequency": "daily", "calendar": "XSHG",
   "dates": ["2020-01-02", "2020-01-03", "2020-01-06", "2020-01-07", "2020-01-08", "2020-01-09"],
   "pipeline_order": ["missing_check", "window"],
   "min_periods": 5,
   "covers": ["S2"],
   "input": {"close": [5.0, 5.0, 5.0, 5.0, 5.0, 5.0]},
   "expected": {"length": 6, "null_count": 6,
     "last": null,
     "series": [null, null, null, null, null, null]}},
  {"id": "GV-07",
   "metric_spec_id": "fin:metric_spec:winsorize.close.symmetric.1pct",
   "scenario": "normal",
   "expression": "winsorize(close, 0.01)",
   "unit": "cny", "frequency": "daily", "calendar": "XSHG",
   "dates": ["2020-01-02", "2020-01-03", "2020-01-06", "2020-01-07", "2020-01-08", "2020-01-09"],
   "pipeline_order": ["missing_check", "winsorize"],
   "winsorize_quantiles": {"lower": 10.2, "upper": 12.8},
   "covers": ["winsorize", "S4"],
   "input": {"close": [10.0, 10.1, 10.2, 10.5, 11.0, 13.5]},
   "expected": {"length": 6, "null_count": 0,
     "last": 12.8,
     "series": [10.2, 10.2, 10.2, 10.5, 11.0, 12.8]}},
  {"id": "GV-08",
   "metric_spec_id": "fin:metric_spec:return.mean.5d.annualized.252t",
   "scenario": "normal",
   "expression": "mean(close / lag(close, 1) - 1, 5) * 252",
   "unit": "ratio", "frequency": "daily", "calendar": "XSHG",
   "dates": ["2020-01-02", "2020-01-03", "2020-01-06", "2020-01-07", "2020-01-08", "2020-01-09"],
   "pipeline_order": ["missing_check", "window"],
   "min_periods": 5,
   "annualization": {"factor": 252, "basis": "trading-days"},
   "covers": ["mean", "S6"],
   "input": {"close": [10.0, 10.5, 11.55, 12.155, 11.0, 12.1]},
   "expected": {"length": 6, "null_count": 5, "tolerance": 1e-12,
     "last": 10.450859728506778,
     "series": [null, null, null, null, null, 10.450859728506778]}},
  {"id": "GV-09",
   "metric_spec_id": "fin:metric_spec:fx.amount_usd_to_cny.1d",
   "scenario": "normal",
   "expression": "amount_usd * fx(USD, CNY)",
   "unit": "cny", "frequency": "daily", "calendar": "XSHG",
   "dates": ["2020-01-02", "2020-01-03", "2020-01-06", "2020-01-07", "2020-01-08"],
   "pipeline_order": ["missing_check"],
   "fx_table": {"USD_CNY": 7.0},
   "covers": ["unit", "fx", "S7"],
   "input": {"amount_usd": [100.0, 110.0, 105.0, 120.0, 130.0]},
   "expected": {"length": 5, "null_count": 0,
     "last": 910.0,
     "series": [700.0, 770.0, 735.0, 840.0, 910.0]}},
  {"id": "GV-10",
   "metric_spec_id": "fin:metric_spec:adjclose.forward.equality.1x",
   "scenario": "ex-dividend-at-index-4",
   "expression": "close * adjust_factor",
   "unit": "cny", "frequency": "daily", "calendar": "XSHG",
   "dates": ["2020-01-02", "2020-01-03", "2020-01-06", "2020-01-07", "2020-01-08", "2020-01-09"],
   "pipeline_order": ["missing_check", "adjust"],
   "covers": ["adjust", "S4"],
   "input": {"close": [10.0, 10.5, 11.55, 12.155, 11.0, 12.1],
     "adjust_factor": [1.0, 1.0, 1.0, 1.0, 0.5, 0.5]},
   "expected": {"length": 6, "null_count": 0,
     "last": 6.05,
     "series": [10.0, 10.5, 11.55, 12.155, 5.5, 6.05]}},
  {"id": "GV-11",
   "metric_spec_id": "fin:metric_spec:volatility.close_to_close.252d.sma",
   "scenario": "normal-253pt-lcg",
   "expression": "std(log(close / lag(close, 1)), 252)",
   "unit": "ratio", "frequency": "daily", "calendar": "XSHG",
   "dates_note": "2020-01-02 起连续 253 个 XSHG 交易日（求值与具体日期值无关，日历仅为窗口语义标注）",
   "pipeline_order": ["missing_check", "window"],
   "min_periods": 252,
   "covers": ["std", "ddof-1", "window-252", "S3"],
   "input": {"generator": "MINSTD-LCG: x0=600519, a=16807, m=2147483647, close[n]=100*x[n]/m",
     "length": 253},
   "expected": {"length": 253, "null_count": 252, "tolerance": 1e-12,
     "last": 1.4962571239400766}},
  {"id": "GV-12",
   "metric_spec_id": "fin:metric_spec:rounding.half_even.4d.demo",
   "scenario": "half-even-boundary",
   "expression": "close",
   "unit": "ratio", "frequency": "daily", "calendar": "XSHG",
   "dates": ["2020-01-02", "2020-01-03", "2020-01-06"],
   "pipeline_order": ["missing_check", "rounding"],
   "rounding": {"digits": 4, "mode": "half_even"},
   "covers": ["S8"],
   "input": {"close": [0.01225, 0.01235, 0.01245]},
   "expected": {"length": 3, "null_count": 0,
     "last": 0.0124,
     "series": [0.0122, 0.0124, 0.0124]}}
]
```

**机械核验协议（P-013 验收标准「每个口径附输入 + 期望输出」的回归承载；E1 可重放——Python 3.10+ 纯标准库，与本仓三校验器同运行时，仓根执行；期望读数：12 行全 PASS，2026-12-25 实测通过）**：

```python
import json, math, re
from decimal import Decimal, ROUND_HALF_EVEN

d = open("spec/finance2kg-knowledge-engineering/DESIGN.md", encoding="utf-8").read()
gvs = json.loads(re.search(r"```golden-vectors\n(.*?)\n```", d, re.S).group(1))

def lcg(n, seed=600519):
    x, out = seed, []
    for _ in range(n):
        x = 16807 * x % 2147483647
        out.append(100.0 * x / 2147483647)
    return out

def lag(a, k): return [None]*k + a[:len(a)-k]
def sdiv(a, b): return [None if (x is None or y is None or y == 0) else x/y for x, y in zip(a, b)]
def slog(a): return [None if x is None else math.log(x) for x in a]
def sdec1(a): return [None if x is None else x - 1.0 for x in a]
def smul(a, c): return [None if x is None else x*c for x in a]
def rmean(a, w, mp):
    out = []
    for i in range(len(a)):
        win = [x for x in a[max(0, i-w+1):i+1] if x is not None]
        out.append(sum(win)/len(win) if len(win) >= mp else None)
    return out
def rstd(a, w, mp):
    out = []
    for i in range(len(a)):
        win = [x for x in a[max(0, i-w+1):i+1] if x is not None]
        if len(win) < mp or len(win) <= 1:
            out.append(None); continue
        m = sum(win)/len(win)
        var = sum((x-m)**2 for x in win)/(len(win)-1)
        out.append(math.sqrt(var) if var > 0 else None)  # 求值语义 2：方差 0 -> null
    return out

def evaluate(gv):
    inp = gv["input"]
    e, mp = gv["expression"], gv.get("min_periods")
    if e == "amount_usd * fx(USD, CNY)": return smul(inp["amount_usd"], gv["fx_table"]["USD_CNY"])
    c = lcg(inp["length"]) if "generator" in inp else inp["close"]
    if e == "close / lag(close, 1) - 1": return sdec1(sdiv(c, lag(c, 1)))
    if e == "log(close / lag(close, 1))": return slog(sdiv(c, lag(c, 1)))
    if e == "mean(close / lag(close, 1) - 1, 3)": return rmean(sdec1(sdiv(c, lag(c, 1))), 3, mp)
    if e == "std(log(close / lag(close, 1)), 5)": return rstd(slog(sdiv(c, lag(c, 1))), 5, mp)
    if e == "std(log(close / lag(close, 1)), 252)": return rstd(slog(sdiv(c, lag(c, 1))), 252, mp)
    if e == "mean(close / lag(close, 1) - 1, 5) * 252": return smul(rmean(sdec1(sdiv(c, lag(c, 1))), 5, mp), 252)
    if e == "winsorize(close, 0.01)":
        q = gv["winsorize_quantiles"]
        return [min(max(v, q["lower"]), q["upper"]) for v in c]
    if e == "close * adjust_factor": return [x*y for x, y in zip(c, inp["adjust_factor"])]
    if e == "close":
        dg = gv["rounding"]["digits"]
        return [float(Decimal(repr(v)).quantize(Decimal("1e-%d" % dg), rounding=ROUND_HALF_EVEN)) for v in c]
    raise ValueError("unknown expression: " + e)

fails = 0
for gv in gvs:
    out, exp = evaluate(gv), gv["expected"]
    tol = exp.get("tolerance", 0.0)
    def eq(a, b, tol=tol):
        return (a is None and b is None) or (a is not None and b is not None and abs(a-b) <= tol)
    checks = [len(out) == exp["length"],
              sum(1 for v in out if v is None) == exp["null_count"],
              eq(out[-1], exp["last"])]
    if "series" in exp:
        checks += [eq(a, b) for a, b in zip(out, exp["series"])]
    ok = all(checks)
    fails += (not ok)
    print("PASS" if ok else "FAIL", gv["id"])
print("golden vectors: %d/%d PASS" % (len(gvs) - fails, len(gvs)))
```

**判读规则**：① PASS 条件 = 12 向量全部通过三断言面（长度 / null 计数 / 末端值；`series` 存在时另加逐点比对，容差 `tolerance`）；② 协议按**表达式模式表**分派——这是实现期通用 parser 的设计占位，协议核验的是「向量集自洽 + 期望值与参考求值语义一致」，**不**核验「任意表达式的 parser 正确性」；Step 9 实现期的回归门禁（§8.7.1）须以同一向量集驱动通用 parser 与领域求值器，不得只跑本协议；③ 向量集变更须同批重算全部期望值并过协议，禁止只改输入或只改期望。

**回归要求**：基准算例随口径版本进入 `tests/`，每次 CI（§8.7.1）与每次发布回归都要重算并比对；**本仓（仅设计文档交付）以机械核验协议的实测读数为判据，`tests/` 落盘属 P-014 实现期动作**。

---

## 3. 底层数据源管理

### 3.1 数据源分层与注册表

所有数据源必须登记入册，未登记的数据不得进入管线。注册表字段：

```yaml
source_id: cn.wind.ashare.daily          # 命名：{域}.{提供方}.{库}.{频率}
name: A股日频行情（预留）
tier: S4                                # S1学术 / S2教学 / S3公开网络 / S4专业源（预留）
provider: Wind
connector: rest_api                     # 预留给定的实现
license: commercial                      # commercial | public | internal | local-only
sensitivity: local-only                  # public | internal | local-only（禁止 egress）
freshness_sla: P1D
coverage_from: 1990-01-01
update_frequency: daily
priority: 2                              # 同主题多源时的保留优先级
publish_rights: internal-only            # internal-only | derived-ok | public（对外发布权，§3.4）
odcs_contract: contracts/cn.wind.ashare.daily.yaml   # ODCS 契约文件路径（§3.2）
status: reserved                         # live | reserved | deprecated
notes: "本期不实跑，仅定义字段映射与接入契约"
```

**S1 学术层**（本期实接）

| source_id | 内容 | 接入 | 许可 | SLA | 优先级 |
|-----------|------|------|------|-----|--------|
| local.paper.pdf | %PAPER_ROOT% 论文库（约 1200 PDF，含 50 .caj） | 本地文件扫描 | 混合（待逐篇标注） | 静态 | 1 |
| api.arxiv | arXiv 预印本 | Atom API（1 req/3s 礼貌） | public | P1D | 2 |
| api.crossref | 已发表文献 DOI 元数据 | REST API（50 req/s） | public | P1D | 1 |
| api.semanticscholar | 引用图谱、影响力 | REST API（100/5min） | public | P7D | 3 |
| api.openalex | 全领域元数据、机构、主题 | REST API（100k/day） | public | P1D | 3 |
| api.unpaywall | 开放获取全文链接 | REST API | public | P1D | 4 |
| web.ssrn | SSRN 工作论文 | HTML 抓取（无稳定 API） | public | P7D | 4 |

> **限流参数提示**：上表中的 arXiv / CrossRef / OpenAlex / Semantic Scholar 限流数值来自本地既有选型文档的历史约定，属**待复核的设计参考值**，实施前须按各源当前官方 etiquette 政策重新确认，并固化到 ODCS 契约的 `serviceLevel` 中。

**S2 教学与内部层**

| source_id | 内容 | 接入 | 敏感度 |
|-----------|------|------|-------|
| local.textbook.kb | %TEXTBOOK_ROOT% 教材章节、math_kg_schema 产出 | 本地 JSON/图文件 | internal |
| local.textbook.books | textbook 目录下教材 PDF（Arbitrage+Theory、连续时间资产定价、wiley finance 等） | 本地扫描 | internal |
| local.notes | 讲义、PPT、内部研究笔记 | 本地扫描 | internal |
| local.paper.skills | %PAPER_ROOT% pilot_distill 产出的方法论卡片 | 本地 JSON/MD | internal |

**S3 公开网络层**

| source_id | 内容 | 接入 | 备注 |
|-----------|------|------|------|
| web.macro.public | 公开宏观统计（统计局、央行、FRED、世界银行） | 公开下载/API | 每个子源单独登记，记录口径变更史 |
| web.exchange.disclosure | 交易所公开披露、上市公司公告与定期报告 PDF | 网页/PDF 抓取 | 保留公告编号与披露日期 |
| web.paper.meta | 学术元数据聚合（DOI↔arXiv↔SSRN 对齐） | API 编排 | 用于去重与消歧 |

**S4 专业金融数据源（本期只预留接口，不实跑）**

| source_id | 内容 | 状态 |
|-----------|------|------|
| cn.wind.* | Wind 数据库（行情、财务、因子、估值） | reserved |
| cn.ifind.* | 同花顺 iFinD | reserved |
| cn.choice.* | 东方财富 Choice | reserved |
| global.refinitiv.* | Refinitiv / Bloomberg | reserved |

**预留接口契约**（本期不实跑，仅定义）：S4 源一旦接入，必须提供到 canonical 模型的字段映射；字段映射缺失即为接入失败，不得"先落地后补映射"。

| canonical 字段 | 通用映射要求 | 金融特有要求 |
|-------------|-------------|-------------|
| series.value | 数值 + 单位 | 必须标注复权方式（不复权/前复权/后复权） |
| series.time | 时间戳 + 频率 + 时区 | 必须标注交易日历（A股/港股/美股/连续） |
| series.entity | 标的标识 | 必须映射到 fin:asset ID，保留原代码为 alias |
| series.adjustment | — | 加工规则必须落成 transformation 节点，不得只写在备注里 |
| series.snapshot | 拉取时间 | 必须可回溯到具体快照版本，否则不可复现 |

### 3.2 Connector 协议：以 ODCS 为准 + 金融域扩展（v1.2 新增，见 V1.1-06）

v1.1 自定义了 Connector 六方法。v1.2 改为：**数据契约部分直接采用 ODCS**（Open Data Contract Standard，Bitol 维护、LF AI & Data 治理、Apache-2.0、版本化），金融域确需而 ODCS 未覆盖的字段作为**扩展位**另立命名空间，不污染标准字段。

**契约分层**：

| 层 | 规范 | 内容 |
|----|------|------|
| 契约本体 | **ODCS** | schema（字段、类型、可空）、quality rules（质量规则）、service level（时效/可用性承诺）、version（契约版本） |
| 金融扩展 | `x-finance.*` | 复权方式、交易日历、vintage、许可与敏感度、发布权利、PIT 绑定语义 |
| 运行时 | Connector 实现 | fetch/normalize/fingerprint/health 的执行行为，不进入契约文件 |

**契约文件（示意，ODCS 结构 + 金融扩展位）**：

```yaml
apiVersion: odcs.io/v3.2
kind: DataContract
metadata:
  name: cn.wind.ashare.daily
  version: 1.2.0
  owners: [data-team]
spec:
  schema:
    type: object
    properties:
      ticker: {type: string}
      trade_date: {type: string, format: date}
      close: {type: number}
  quality:
    - rule: uniqueness
      on: [ticker, trade_date]
      severity: error
    - rule: range
      on: [close]
      min: 0
  serviceLevel:
    freshness: P1D
    availability: 99.5%
  x-finance:
    adjustment: {enum: [none, fwd, back]}      # 复权方式
    calendar: {enum: [XNYS, XSHG, XHKG, cont]} # 交易日历
    vintage: {required: true}                 # 是否存 vintage 快照
    sensitivity: {enum: [public, internal, local-only]}
    publish_rights: {enum: [internal-only, derived-ok, public]}
    pit_binding: {required: true}             # 是否要求 as_of 绑定
```

**运行时契约（在 ODCS 之上追加的四条行为约定）**：

1. fetch 必须可分页、可断点、可限速，不得一次性拉全量。
2. normalize 必须产出带 provenance 的记录，每条记录携带 source_id、fetched_at、raw_locator（如页码/URL/行号）。
3. fingerprint 用于增量：指纹未变则跳过拉取，指纹变了则只拉增量。
4. 所有写入默认 --dry-run，执行需显式 --execute（继承 %PAPER_ROOT% 的防破坏约定）。

**与 ODCS 的字段映射**：§3.1 的 source registry 字段与 ODCS 一一映射（`name` ↔ `metadata.name`、`freshness_sla` ↔ `serviceLevel.freshness`、`license/sensitivity` ↔ `x-finance.*`），registry 不再另起字段体系。

1. fetch 必须可分页、可断点、可限速，不得一次性拉全量。
2. normalize 必须产出带 provenance 的记录，每条记录携带 source_id、fetched_at、raw_locator（如页码/URL/行号）。
3. fingerprint 用于增量：指纹未变则跳过拉取，指纹变了则只拉增量。
4. 所有写入默认 --dry-run，执行需显式 --execute（继承 %PAPER_ROOT% 的防破坏约定）。

### 3.3 统一数据规范（canonical 模型）

所有源在 L1 归一后必须落到以下六类记录之一：

| canonical 类型 | 关键字段 | 来源映射 |
|--------------|---------|---------|
| Document | doc_id, source_id, title, authors[], year, venue, identifiers{doi,arxiv,ssrn}, lang, pages[], content_hash, license, sensitivity | PDF/MD/公告/研报 |
| Chunk | chunk_id, doc_id, type(section/table/formula/paragraph), locator{page,section,table_id}, text, tokens, headings_path[] | Document 派生 |
| Table | table_id, doc_id, caption, columns[], rows[], unit, period, source_note | PDF 表格抽取 |
| Series | series_id, entity_id, indicator_ref, frequency, calendar, value[], unit, adjustment[], as_of, snapshot_id | 行情/财务/宏观 |
| EntityRecord | entity_id, type, canonical_id, aliases[], attributes{}, valid_from, valid_to | 标的/因子/公司档案 |
| ProvenanceRecord | prov_id, subject_id, predicate, object_ref, activity, agent, ts, locator | 全链自动生成 |

**统一 ID 与去重键**：

| 实体类型 | 主键优先级 | 兜底 |
|---------|-----------|------|
| 文献 | DOI → arXiv ID → SSRN ID → 标题模糊（rapidfuzz ≥ 0.85）+ 作者首字 + 年份 → 内容哈希 | 冲突进复核队列 |
| 标的 | 交易所代码 + 市场 → ISIN → (名称, 交易所) | 人工 |
| 指标口径 | (指标, 算法, 窗口, 变体) 四元组 | 版本号区分 |
| 因子 | (家族, 名称, 定义版本) 三元组 | 版本号区分 |

### 3.4 数据质量、许可与敏感度治理

**数据层四类质量校验**（在 Connector 落库时执行，不通过则拒绝入库）：

| 校验 | 规则 | 失败处理 |
|------|------|---------|
| 完整性 | 必填字段非空率 ≥ 99%，关键数值字段缺失率 ≤ 0.5% | 隔离 + 告警 |
| 唯一性 | 去重键冲突率 ≤ 0.1% | 进复核队列 |
| 时效性 | as_of 与拉取时间差 ≤ 该源 SLA | 标记 stale，不进问答通道 |
| 可解析性 | 文档可提取正文比例 ≥ 95%（扫描件走 OCR 兜底） | 降级为待处理 |

**敏感度分级与出网约束**（承接 %PAPER_ROOT% 的 sensitivity: local-only 约定）：

| 级别 | 含义 | 出网 | 用途 |
|------|------|------|------|
| public | 已公开文献/公开披露 | 允许 | LLM 抽取可用云端模型 |
| internal | 内部讲义、内部笔记、内部口径 | 禁止原始出网；仅脱敏片段可出网 | 抽取须走本地模型 |
| local-only | 内部笔记含未发表观点、DOI 未公开部分 | 全面禁止 egress | 抽取须本地模型，且日志不得记录正文片段 |

分级写入 registry 的 sensitivity 字段，抽取器按记录级读取该字段决定调用哪个模型端点。

**发布权利与可见性（v1.2 新增，见 V1.1-15）**：registry 增加 `publish_rights`（internal-only / derived-ok / public），与敏感度共同决定该源派生知识的可见边界。

| publish_rights | 含义 | 派生知识的处置 |
|---------------|------|-------------|
| internal-only | 仅内部使用，禁止再发布 | 派生的 claim / metric_spec 自动降级为"仅内部可见"；对外发布时以引用形式呈现，不复制原文 |
| derived-ok | 允许发布衍生结论，但须附来源与口径 | 可对外发布，须带 evidence locator 与 metric_spec ID |
| public | 公开数据 | 可对外发布 |

- 内部发布与对外发布采用**两套可见性策略**；对外包生成前必须过一遍 publish_rights 过滤，命中 internal-only 的派生内容一律不进入对外包。
- 派生知识继承源的最严约束：source 为 internal-only 时，其派生结论不得因"已被抽取与加工"而获得更宽的发布权。

**多源优先级与保留规则**（承接 %PAPER_ROOT% 去重策略）：期刊正式版 > 修订版 SSRN > 初始 SSRN > 会议论文 > 网页转载；同级别取最早可获得的正式出版日期为准。

### 3.5 血缘：从数据源到 claim

血缘分两级，均需落到字段级。

**数据级血缘（表/列级）**

```
raw.snapshot(文件) → data_source → data_field → transformation → metric_spec → concept
```

每个 metric_spec 必须能回答：取自哪个 data_source 的哪个 data_field？经过哪些 transformation？对应哪个 snapshot（as_of + content_hash）？任一环缺失，该口径不得进入可复算通道。

**知识级血缘（claim 级）**

```
claim → evidence(ref, locator) → paper/finding → chunk/page → document → snapshot
```

claim 的 evidence[].locator 必须精确到页码/章节/定理号/表号，否则视为不可溯源，认证时直接驳回。

### 3.6 向后兼容与再生成

- **raw 层是唯一真源**：任何规范化结果都可由 raw + 规则重放生成，因此规则变更只需重跑，不需迁移历史产物。
- **规范化规则必须版本化**：规则集升版时，旧版本产物自动重算，新旧并存直至切换完成。
- **元数据回填**：DOI 迟到、SSRN→期刊版更新等情形，通过回填任务定向补齐，不触发全量重跑。
- **禁止原地改写历史快照**：修正只能以新快照表达。

### 3.7 快照与可复现

- **原始只写不改**：L0 原始区按内容寻址存储（sha256），同名不同内容并存，路径 = raw/{source_id}/{yyyy}/{mm}/{hash_prefix}/{hash}。
- **快照号**：每次批量拉取生成 snapshot_id = {source_id}@{as_of}#{batch_hash}，claim 与 series 均引用 snapshot_id。
- **可复现契约**：给定同一 ontology_version + 同一批 snapshot_id + 同一 pipeline_run_id，必须能重建出同一份发布图谱。Pipeline 必须把"模型名称 + 版本 + 温度 + 提示词哈希 + 随机种子"写入运行元数据——这是 LLM 参与抽取后仍可复现的唯一前提。
- **保留策略**：raw 层长期保留；L1/L2 中间层按版本保留 3 个大版本；vector index 可重建，不长期保留。

### 3.8 Point-in-Time 纪律：已知性与生效性分离（v1.1 新增，见 D9）

双时间模型（§6.4）解决的是"某个时点上，定义/口径是什么"；但**定义当时是什么**与**这个数当时是否已经可知**是两件事。宏观数据会修订（初值与修订值不同），财报会在更正公告后调整，指数成分会在事后调整——这些都会把未来信息带进历史结论。

**三种时间语义**：

| 语义 | 含义 | 存储字段 | 典型来源 |
|------|------|---------|---------|
| `business_valid` | 业务上生效的区间 | valid_from / valid_to | 口径定义、因子定义、政策生效 |
| `known_at` | 该值在何时才可被外部观测到 | known_at | 宏观初值与修订值、财报披露日、指数成分调整公告 |
| `transaction_time` | 知识库何时记录了这条知识 | created_at / updated_at | 抽取与入库时刻 |

**六条规则**：

1. **事实类查询必须声明 as_of**：任何产出历史数值序列或历史状态判定的接口，调用方必须给出 `as_of`（"我站在哪个时点看"）。未声明 → 由 G1-PIT 门禁拒绝执行（§8.7）。
2. **可修订数据按 vintage 存**：宏观、财报、指数成分等不得只存"最新值"。快照号扩展为 `{source_id}@{as_of}#{vintage}#{batch_hash}`；同一字段的多个 vintage 并存，由 `known_at` 决定可见性。
3. **两套值并列而非覆盖**：`as_of=2020-06-30` 取的是"2020-06-30 当时已知的值"（含当时的初值），而不是"2020-06-30 的最终修订值"。两者必须同时可取。
4. **公告日 ≠ 生效日**：指数成分调整、评级变更、可转债转股等必须分别记录 `announced_at` 与 `effective_at`；回测按 `announced_at` 可见性、生效按 `effective_at` 判定。
5. **派生结论继承可知性约束**：任何依赖某个数值字段的 claim，其 `known_at` 下界不得早于该字段在该时点的可知时刻。
6. **PIT 自检**：每个发布版本必须通过"无前视"抽检——随机抽取历史时点，校验其引用的事实全部在该时点可知（见 §8.9 第 2 项）。

**与双时间模型的关系**：双时间是必要条件，PIT 是充分条件——只有 valid/transaction 双时间仍不足以防前视，因为"知道这个值"是第三条时间轴。§6.4 的 stale/expired 判定也须以 `known_at` 为准，而非仅以 valid_time 判定。

**落地锚点**：RelBench v2 的 leakage-safe 时间切分（关系库→异质时序图，按时间切 train/validation/test）；PIT 回测实践中关于 point-in-time 数据与 survivorship/look-ahead bias 的讨论；QuantConnect LEAN 的事件驱动证券主数据模型。

**范围声明**：本节约束**知识库自身的事实层与结论层**。下游回测引擎是否正确使用本库，由回测侧自行承担 PIT 责任，但本库必须提供使其可承担责任的接口（`as_of` 入参、`vintage` 索引、`announced_at`/`effective_at` 双字段）。

### 3.9 源质量轴、交叉验证轴与材料处理轴（v1.9 回写，P-026 / P-027 落地成果）

P-026 / P-027 落地后，断言治理在 A/B/C（断言强度）× E1–E5（取证等级）× T1–T4（发布主体形式）之外新增三组正交轴；同一条外部源**同记 T 与 Q**（T 回答「谁发布」，Q 回答「源本身有多硬」）。总纲只承载定位与指针，**细节一律见原始文档**（索引式回写，控制内容膨胀——[DEC-028](../../docs/decisions/DECISION_REGISTRY.md)）：

| 轴 | 回答的问题 | 生效词表 | 逐条登记面 | 聚合面与门禁 |
|----|-----------|---------|-----------|------------|
| 源质量（Q） | 这份源本身有多硬 | [适配层 §3](../../docs/ASSERTION_EVIDENCE_FRAMEWORK.md)：Q1–Q5 + PROMPT 五维 | [RESEARCH §2.5](./RESEARCH.md) | — |
| 交叉验证（X） | 多份源是否互证 | [适配层 §2.1–2.4](../../docs/ASSERTION_EVIDENCE_FRAMEWORK.md)：独立性组 / 多样性 / 仲裁 / 确定性 | RESEARCH §2.5 | [M7 §6](../../docs/M7_EVIDENCE_LOG.md) + M10 |
| 材料处理（M） | 材料→断言转换是否可审计 | [适配层 §3.1](../../docs/ASSERTION_EVIDENCE_FRAMEWORK.md)：五闸 / 四层判别 / 不可识别标记 | RESEARCH §2.5 四列 + 附录 C 三态 | [M7 §7](../../docs/M7_EVIDENCE_LOG.md) + M11 |

**生效范围与实施位相**：M10 / M11 对 2026-12-25 后新增断言生效（存量不追溯，上游 P-173 先例），判据已纳入 §8.7.1 CI 门禁表；机械触发执行属 Step 9（P-014）。提案全文与评审结论见 [SOURCE_QUALITY_CROSSVALIDATION](../../docs/SOURCE_QUALITY_CROSSVALIDATION.md)、[NOISY_SOURCE_EXTRACTION](../../docs/NOISY_SOURCE_EXTRACTION.md)。


---

## 4. 知识抽取与打标

### 4.1 抽取分层

抽取不是一个动作，而是四层，每层产出不同粒度、可独立评测：

| 层 | 任务 | 输入 | 输出 | 可否独立评测 |
|----|------|------|------|------------|
| E1 结构解析 | 版面还原、表格/公式/公式编号抽取、正文切分 | PDF/图片 | 结构化文档树 | 可（版面还原准确率） |
| E2 文档理解 | 章节角色识别（摘要/方法/实验/结论/附录）、要素定位 | 结构化文档树 | 角色标注 chunk | 可（角色分类 F1） |
| E3 语义抽取 | 方法/定理/发现/口径/因子的结构化抽取 | 角色化 chunk | 候选实体与关系 | 可（抽取 precision/recall） |
| E4 断言合成 | 把抽取结果组装成带证据、范围、置信度的 claim | E3 结果 + 证据定位 | claim | 可（claim 级评测） |

**关键约束**：E3 与 E4 分离的理由——E3 可以被不同上层任务复用（知识图谱构建、检索索引），而 E4 依赖本体系的 claim 契约。混在一起会导致换上层任务就得重抽全部语料。

### 4.2 解析层工具链

承接 %PAPER_ROOT% 已完成的选型（不重复论证），按接入优先级固化：

| PDF 类型 | 占比 | 主工具 | 兜底 | 输出 |
|----------|------|--------|------|------|
| 原生数字英文论文 | ~55% | Marker v1.6+ | PyMuPDF | Markdown + JSON |
| 原生数字中文论文 | ~15% | PaddleOCR 3.1 | MinerU | Markdown + 版面 JSON |
| 扫描版/老论文 | ~10% | PaddleOCR 3.1 + 去噪 | — | 同上（引用 %TEXTBOOK_ROOT% 的 denoise 管线） |
| SSRN/Working Paper | ~15% | Marker | PyMuPDF | 同上 |
| .caj 中文学位论文 | ~5% | CAJViewer 导出 PDF → PaddleOCR | 文本直提 | 同上 |

> **工具版本提示**：上表中的 Marker / PaddleOCR 版本号沿用本地既有选型结论，属**待复核的设计参考值**；实跑前须复核当前版本号与中文、扫描件精度表现，确认后再固化。

**解析层强制要求**（比 %PAPER_ROOT% 更严，因为本体系需要页级与表级定位）：

1. **保留页码锚点**：每个 chunk 必须带 `## Page N` 级锚点，否则 claim 的 evidence.locator 无法落到页，溯源链断裂。
2. **保留公式编号与表格编号**：定理/公式/表的引用关系（如"由定理 3.2"）是方法演进链的关键边。
3. **表格保留原始数值与单位**：不做单位换算，换算在 L1 规范化统一进行（见 §3.3）。
4. **解析失败必须可见**：无法解析的文档进入显式失败队列，不得静默跳过——%PAPER_ROOT% 诊断中"文件名不可读、数量靠估"的问题正是静默统计的产物。

### 4.3 结构化抽取契约

E3 抽取遵循 %PAPER_ROOT% 已定的五元组结构（methods, theorems, models, datasets, empirical_findings），并扩展为投研域七元组：

```json
{
  "doc_id": "fin:paper:doi:10.2307/2328115",
  "extraction_version": "paper_structured/v2",
  "methods": [
    {"name": "Heston 模型", "canonical_id": "fin:method:en:heston_model",
     "family": "随机波动率", "formal_definition": "...", "assumptions": ["无套利", "常数息差"]}
  ],
  "theorems": [
    {"name": "Heston 欧式期权闭式解", "statement_latex": "...", "locator": "p.1087 Thm.3",
     "assumptions": ["连续扩散", "无股息"]}
  ],
  "models": [{"name": "SABR", "relation_to": "generalizes", "target": "fin:method:en:heston_model"}],
  "datasets": [{"name": "OptionMetrics", "coverage": "1993-2004", "frequency": "daily"}],
  "empirical_findings": [
    {"description": "SABR 微笑校准优于 Heston", "effect_size": "...", "significance": "...",
     "sample": "SPX 1993-2004", "locator": "p.1094 Table 7"}
  ],
  "claims": [
    {"statement": "...", "claim_type": "empirical", "subject": "...", "predicate": "outperforms",
     "object": "...", "scope": {"universe": "SPX", "period": "1993-2004"},
     "evidence_locator": "p.1094 Table 7", "confidence": 0.88}
  ],
  "metric_specs": [
    {"name": "已实现波动率", "formula": "sqrt(mean(r_t^2, N))", "window": "N", "frequency": "daily",
     "adjustment": "无", "locator": "p.1097 Eq.(12)"}
  ],
  "factors": [
    {"name": "规模因子", "family": "Fama-French", "definition_ref": "fin:factor:ff:size.2015",
     "universe": "NYSE/AMEX/NAASDAQ", "rebalance_freq": "annual"}
  ],
  "assets_mentioned": [{"raw": "S&P 500", "resolved_id": "fin:asset:us:SPX", "confidence": 0.99}],
  "tags": {"topic_path": ["04_Asset_Pricing", "01_Factor_Models"], "evidence_grade": "L2",
           "asset_class": ["equity"], "locale": "US", "lang": "en"}
}
```

**抽取契约的三条硬规则**：

1. **canonical_id 必须来自受控词表**：LLM 不得自行创造实体 ID，只能从别名词典/已有本体中选取；不在词表中的输出进 `new_candidate` 列表，走词表准入流程。这直接对应 %PAPER_ROOT% 的 P2 教训（关键词表膨胀 188%）。
2. **locator 必填**：无页码/表号的抽取结果标记 `locator_missing`，不得进入 E4。
3. **未知即未知**：LLM 不得为填空而猜测；契约字段允许 `null`，并要求在 `unknown_fields` 中列出。

### 4.4 少样本注入与抽取自检

承接 %TEXTBOOK_ROOT% 的 CaseRepository 与 ReflectionAgent 机制（每种 kind 准备 5 个高质量金融论文 case 注入 + 抽取后自校验）：

- **Case 库**：按抽取类型准备黄金样例（方法抽取、发现抽取、口径抽取、因子抽取），每类 ≥ 5 例，随本体版本演进。
- **自检回路**：抽取结果先过 ReflectionAgent（结构校验 + 与 case 模式比对 + 自洽性检查），失败则回炉重抽（最多 N 次），仍失败则降级为待审。
- **对抗审查**：抽取产物的 schema 违规、越界断言、ID 不在词表等问题由 critic 级检查器按 PASS / FIX / REJECT 判决（承接 %TEXTBOOK_ROOT% 的三值判决），REJECT 直接隔离，不进入下游。

### 4.5 公式与数值抽取

金融文献的核心知识载体是公式与其数值表现，因此单独设抽取通道：

| 抽取对象 | 方法 | 校验 |
|---------|------|------|
| 行内/行间公式 | LaTeX 还原（Marker 对 arXiv 论文保留较好，金融符号 dW_t / E / F 需专项校准） | 符号变量字典一致性检查 |
| 公式编号与引用 | 编号-公式-正文引用三元组 | 悬空引用检测（引用了不存在的编号即失败） |
| 表格数值 | 版面重建 + 单元格对齐 | 行数/列数一致、合计行交叉验算 |
| 可复现算例 | 数值复现（承接 %PAPER_ROOT% pilot_distill 的 numerical replication） | 与原文数值比对，容差内通过 |

**数值复现的做法**：抽取出的公式连同参数与原文算例结果组成可执行断言，交给数值求值器重算，与原文数值比对。这一步同时完成三件事——验证抽取正确性、验证公式语义、产出可复算的 metric_spec 算例。

### 4.6 打标体系

打标是维度化的，不是单一标签集：

| 维度 | 取值示例 | 标签治理规则 |
|------|---------|-------------|
| T1 主题树 | 04_Asset_Pricing / 01_Factor_Models | 树状，父节点继承；沿用 %PAPER_ROOT% 的目录树 |
| T2 SKOS 概念 | 波动率微笑（narrowMatch） | 引用别名词典，不新建 |
| T3 方法族 | 随机波动率 / 深度对冲 | 与 method.family 对齐 |
| T4 资产类别 | equity / derivative / rate / credit / fx / commodity | 封闭枚举 |
| T5 证据等级 | L1 形式化可证 / L2 同行评审实证 / L3 预印本 / L4 工作论文 / L5 内部笔记 / L6 市场数据 | 封闭枚举，直接决定 claim 权重与认证路径 |
| T6 时效标签 | period、as_of、valid_to | 与双时间字段一致 |
| T7 地域制度 | US / CN / HK / EU | 封闭枚举 |
| T8 语言 | zh / en | 与 canonical_id 规则联动 |
| T9 实体类型 | asset / factor / metric / concept | 与本体类目一致 |
| T10 合规标签 | public / internal / local-only | 决定抽取模型端点与出网策略 |

**标签治理三条禁令**（针对 %PAPER_ROOT% 的关键词表膨胀教训）：

1. 禁止在管线代码里写标签；全部外置为受控词表文件，代码只引用标签 ID。
2. 新标签必须走准入流程（提案 → 影响评估 → 生效日期 → 责任人），禁止"发现问题就加一个词"。
3. 每个标签必须有过期复审期；长期零命中的标签自动进入下线评审，防止词表单向膨胀。

### 4.7 元数据抽取与去重键

承接 %PAPER_ROOT% 的多源元数据链：DOI → arXiv ID → SSRN ID → 标题模糊（rapidfuzz ≥ 0.85）+ 作者首字 + 年份 → 内容哈希。

**补充规则**（投研域新增）：

- 文献版本识别：arXiv v1/v2/v3、SSRN 修订版、期刊正式版必须分别建档并建立 `supersedes` 关系，保留旧版本可查。
- 撤稿/更正（retraction/correction）必须作为事件写入 provenance，并使相关 claim 转 disputed。
- 中文文献的 DOI 缺失率高于英文，需依赖 CNKI/万方类元数据（本期仅登记为 S4 预留）。

### 4.8 抽取质量指标

| 指标 | 定义 | 目标 | 评测方式 |
|------|------|------|--------|
| 抽取 precision | 抽取实体/关系中被人工确认正确的比例 | ≥ 0.90 | 200 条 gold set |
| 抽取 recall | gold set 中被正确抽取的比例 | ≥ 0.80 | 同上 |
| locator 完整率 | 带页/表/定理号的抽取占比 | ≥ 0.95 | 自动统计 |
| 数值复现通过率 | 抽出的公式能复现原文算例的比例 | ≥ 0.85 | 自动执行 |
| 越界断言率 | 无证据支撑的断言占比 | ≤ 0.02 | critic + 抽样人工 |
| 标签命中率 | 抽取项被正确打标比例 | ≥ 0.90 | gold set |

---

## 5. 知识消歧与融合

### 5.1 消歧对象：三类，而非一类

通用 KG 消歧只处理"同名实体"。金融域必须处理三类对象，各自需要不同信号：

| 类型 | 典型困境 | 消歧所需信号 |
|------|---------|-------------|
| **实体消歧** | "中国平安"vs"平安银行"；同名公司在不同市场上市 | 代码+市场、别名、属性（行业、上市地）、上下文 |
| **术语消歧** | 同名异义（premium = 风险溢价 / 期权权利金；volatility = 波动率 / 交易量；forward = 远期 / 前瞻指引） | 术语域（context domain）、共现概念、文档主题、别名词典的 disambiguation_note |
| **口径消歧** | 同名指标不同算法（Sharpe 的无风险利率取 0/3M/1Y，是否年化；波动率的收盘价/对数收益/已实现/隐含） | 公式、窗口、单位、频率、样本域、加工规则 |

**口径消歧是金融域特有且最重要的一类**。它的处理方式与其他两类根本不同：口径不合并，而是**并存为不同 metric_spec**，由 `has_variant`/`supersedes` 关系组织，并在查询时按上下文选择或并列呈现。这一决策避免"同名指标静默取一个口径"这一投研中最危险的知识事故。

### 5.2 消歧流水线：四步

```mermaid
flowchart LR
    A["候选生成<br/>别名词典 + 规则 + 向量召回"] --> B["约束过滤<br/>类型/域/时间/来源"]
    B --> C["打分融合<br/>多信号加权 + LLM 判定"]
    C --> D{"置信度分流"}
    D -->|p ≥ 0.92| E["自动合并<br/>写 merge_log"]
    D -->|0.75 ≤ p &lt; 0.92| F["复核队列<br/>抽样人工"]
    D -->|p &lt; 0.75| G["保留独立候选<br/>标记 unresolved"]
    E --> H["融合结果<br/>图谱更新 + 索引重建"]
    F --> H
    G --> H
```

**Step 1 候选生成**（高召回）：
- 别名词典精确/模糊命中（rapidfuzz）
- 向量召回（BGE-M3 1024 维，%TEXTBOOK_ROOT% 已部署 all-MiniLM-L6-v2 与大模型编码器；本体系建议沿用 BGE-M3 以覆盖中英）
- 结构化键匹配（DOI/代码/公式指纹）

**Step 2 约束过滤**（高精度）：
- 类型约束：asset 只能对齐 asset，metric_spec 只能对齐 metric_spec
- 域约束：术语域（options/credit/rates）不跨域
- 时间约束：有效的历史口径与当前口径不可互并
- 来源域约束：不同数据提供方的同名字段默认不合并

**Step 3 打分融合**：

```
score = w1·名称相似度 + w2·类型一致性 + w3·属性一致度 + w4·域一致度
      + w5·证据强度 + w6·先验流行度 + w7·时间一致度 + w8·LLM判定
```

权重必须外置可配（承接 %PAPER_ROOT% 规则外置原则）；LLM 判定只作为其中一项信号，不允许单独决定合并。

**Step 4 分流**：阈值 0.92 / 0.75 为初始建议值，必须用 gold set 校准后固化，不允许拍脑袋。

### 5.3 归并与去重（canonicalize）：先把同义合并，再谈冲突（v1.2 重构，见 V1.1-07）

**为什么顺序不能反**：未归并的同义表述会被冲突检测判成"实质对立"，从而制造伪冲突、抬高冲突率并污染仲裁队列。因此管线固定为：**抽取 → 归并 → 族归集 → 冲突检测 → 消解 → 融合**。

**两级归并**：

| 层级 | 对象 | 判据 | 动作 |
|------|------|------|------|
| 实体级 | 概念 / 口径 / 标的 / 文献 | §5.2 的四步消歧流水线 | 合并实体，写 merge_log，保留重定向表 |
| claim 级 | 断言 | NLI 等价判定 **且** (subject, predicate, object, scope) 一致 | 合并为一条 claim，**证据合并**、置信度按证据强度合成、保留全部原始 locator |

**实体级去重规则**：

| 层级 | 规则 | 保留策略 |
|------|------|---------|
| 文献去重 | DOI → arXiv ID → SSRN ID → 标题模糊 ≥ 0.85 + 作者 + 年份 | 期刊正式版 > 修订版 SSRN > 初始 SSRN > 会议论文 > 网页转载 |
| 同一文献多版本 | arXiv 版本 / SSRN 修订 / 正式版 | 并存 + supersedes 链 |
| 概念合并 | SKOS exactMatch + 域一致 | 合并，保留 alias 历史 |
| 概念聚簇 | 相似度聚类 + 人工锚点 | 输出候选簇，人工确认后固化 |
| 口径合并 | 公式 + 窗口 + 单位 + 频率 + 样本域全等 | 合并；任一项不同即视为不同口径 |
| 标的合并 | 代码+市场优先，其次 ISIN | 保留原代码为 alias |

**claim 级归并规则（v1.2 新增）**：

1. **双条件触发**：NLI 判定为"等价表述"**且** (subject, predicate, object, scope) 一致，方可归并；任一条件不满足则保留为独立 claim。
2. **归并不丢证据**：合并后保留全部来源的 evidence locator；置信度按证据强度合成（既不是取最大值，也不是取平均）。
3. **方向与效应量对齐**：合并前必须检查 effect.direction 与 effect.value 是否同向；方向相反的不是等价表述，转 §5.5 冲突检测。
4. **归并可拆分**：与 merge_log 一致，拆分必须留新记录，禁止删除历史。
5. **零效应不参与归并**：`null_result=true` 的 claim 永不与其他 claim 归并——它们是相反的证据陈述（§2.7）。

**跨语言概念对齐**（承接 %PAPER_ROOT% 中英论文同概念合并问题）：英文 canonical slug 作 ID，中文名作 alias；向量相似度只做召回，最终归并须命中别名词典或经显式判定；同名异义词（premium / volatility / forward 等）必须在别名词典中显式标注，否则视为未消歧。

### 5.4 族归集：把归并后的 claim 编入假设族（v1.2 新增，见 V1.1-07）

归并完成后，所有 claim 按 (subject, predicate) 编入 **claim family**（§2.7）。

| 步骤 | 动作 | 规则 |
|------|------|------|
| 1 | 归族 | 族 ID = 归一后的 (subject, predicate)；族内成员含支持、反对与零效应 |
| 2 | 抽 effect | 成员须携带 effect.value / direction / significance / sample / regime |
| 3 | 算方向一致率 | 一致率 = 同向成员数 / 有效成员数（certified 或 reviewed 且非 obsolete） |
| 4 | 标异质性 | 样本或时期差异大 → heterogeneity_flag = true |
| 5 | 判发表偏差 | 仅含显著结果且无零效应成员 → publication_bias_flag = possible |
| 6 | 定证据等级 | 按 §2.7 的 A/B/C/D 判据派生 evidence_grade |

**族归集与冲突检测的分工**：族内方向相反 → 记为异质性（不建冲突边）；只有同一 (subject, predicate, object, scope) 的互斥断言才进 §5.5。

**重算触发**：新增成员（含 null_result）、成员状态变更、口径版本变更 —— 三者都必须触发族重算，并写入 §7.3 变更日志。

### 5.5 冲突检测与消解：三类冲突，三种处理

| 冲突类型 | 检测方式 | 判定 | 处理策略 | 人工 |
|---------|---------|------|---------|------|
| **语义冲突** | 同概念不同表述；同名异义 | 别名词典与 SKOS 关系类型 | exactMatch 自动合并；closeMatch 进复核；同名异义强制打域标签 | closeMatch 需 |
| **数值冲突** | 同一 (entity, field, as_of) 出现不同值 | 单位归一后比较 | 按 source priority → snapshot 新旧 → 口径优先级依次择优；平局保留双值并标 disputed | 平局需 |
| **结论冲突** | 同一 (subject, predicate) 指向不同 object，且证据强度相当 | claim 对比 + NLI 等价性判定 | 保留双 claim + conflicts_with 边，按证据等级排序并列呈现 | 需（认证时仲裁） |
| **版本冲突** | 口径/因子的 valid 区间重叠 | 双时间区间比较 | 新版 supersedes 旧版，重叠期标 ambiguous | 需（口径负责人） |

**结论冲突的识别工具**：承接 %PAPER_ROOT% pilot_distill 的 NLI 等价性判定（nli_equivalence.py）与假设重叠检测（hypothesis_overlap.py），用于判定两条结论是"等价表述"（应合并）还是"实质对立"（应建冲突边）。这是区分"同义重复"与"学术争议"的关键能力。

**与族层异质性的区分（v1.2）**：同一假设下两条 claim 方向相反，首先归入 **§2.7 的族内异质性**（`heterogeneity_flag`），**不自动升级为结论冲突**；只有针对同一 `(subject, predicate, object, scope)` 给出互斥断言时才建 `conflicts_with` 边。缺此区分会把"证据有分歧"错报成"知识库自相矛盾"，抬高冲突率并污染仲裁队列。

**管线顺序（v1.2 固化）**：claim 抽取（§4.3–§4.4）→ **归并（§5.3）** → **族归集（§5.4）** → **冲突检测与消解（§5.5）** → 融合与回写（§5.6）。顺序颠倒会制造伪冲突：未归并的同义表述会被判成对立结论。

**冲突不做静默消解**：所有冲突写入 `conflict_case` 实体并进入仲裁队列。理由见 D8 决策——金融研究里"给出唯一答案"比"数据答不了"更具误导性。

### 5.6 融合与可回滚

所有融合操作写入不可变 `merge_log`（操作类型、参与实体、依据证据、决策者、时间、是否可逆）：

- 合并实体时保留重定向表（old_id → new_id）与时间戳，历史引用自动跟随。
- 允许按 merge_log 逆向拆分（split），但必须生成新的 merge_log 记录，禁止删除历史。
- 索引重建由 merge_log 增量触发，避免全量重算。

---

## 6. 知识更新迭代

### 6.1 触发源矩阵

| 触发源 | 检测方式 | 影响范围 | 重编译策略 |
|--------|---------|---------|-----------|
| 新增文献 | CrossRef/arXiv 增量 + 本地目录扫描指纹变化 | 新 claim、新方法、新发现 | 增量抽取 |
| 既有文献修订 | 版本号/内容哈希变化 | 该文献全部 claim | 重抽取 + 旧 claim 转 obsolete + 建 supersedes 链 |
| 数据刷新 | snapshot fingerprint 变化 | series + 依赖字段的派生口径 | 局部重算 |
| 口径变更 | metric_spec 版本 +1 | 依赖该口径的 claim 与派生值 | 口径链重算 + claim 重评估 |
| 因子重构 | 因子定义版本变化 | 度量/暴露关系 | 关系重判 + 映射更新 |
| 实体基础信息变更 | 公司/标的档案更新 | 相关 claim 的 scope | 定向刷新 |
| 撤稿/更正 | retraction/correction 事件 | 相关 claim | 转 disputed + 溯源标记 |
| 纠错反馈 | 用户/分析师反馈 | 单条 claim 及其下游派生 | 定向修订 + 规则沉淀 |
| 监管/规则变更 | 人工触发 | 相关口径与合规标签 | 口径链重算 + 全量合规扫描 |

### 6.2 增量管线

```mermaid
flowchart TD
    A["变更检测<br/>fingerprint / 事件 / 人工触发"] --> B["变更集生成<br/>added / updated / deleted / invalidated"]
    B --> C["影响分析<br/>依赖图 + 口径链 + 引用图"]
    C --> D["重算范围裁剪<br/>只重算受影响子图"]
    D --> E["语义重编译"]
    E --> F["冲突检测与仲裁"]
    F --> G["门禁校验<br/>质量硬指标"]
    G -->|通过| H["发布新版本<br/>索引重建 + 清单更新"]
    G -->|不通过| I["回退<br/>保留上一发布版本"]
    I --> C
```

**影响分析依赖图**包含五类依赖边：claim → evidence（证据变更影响结论）、claim → metric_spec（口径变更影响结论有效性）、metric_spec → data_field（字段变更影响口径）、metric_spec → transformation、factor → data_field。依赖图是"局部重算"的基础；无依赖图则每次都退化为全量重编译。

### 6.3 语义重编译策略

借鉴 Auto Ontology 的经验：**每轮编译重选推断类链接，人工编辑的治理项持久保留且立即重新嵌入**。映射到本体系：

| 元素类别 | 每轮重算 | 人工编辑是否保留 | 说明 |
|---------|---------|----------------|------|
| 跨源实体映射（推断类） | 是 | 保留并优先 | 人工确认过的映射不被自动覆盖，但每轮复核其有效性 |
| 口径 ↔ 字段映射 | 否 | 保留 | 属人工治理项，不由模型推断 |
| 口径变体归属 | 否 | 保留 | 同上 |
| claim 抽取 | 仅新增部分 | 保留 | 已有 claim 不重抽，防止证据与状态被覆盖 |
| 证据链 | 追加式 | 保留 | 新证据追加，旧证据不删 |
| 认证状态 | 否 | 保留 | 认证不因重编译失效（否则专家工作被反复推翻） |
| 冲突对 | 新增式 | 保留 | 未决冲突不因重编译而消失 |
| 因子↔标的暴露 | 是 | 保留并优先 | 每轮重判，暴露随数据变化 |

**核心原则**：只有"可由数据/规则重新判定"的推断项才可重算；"由人做出的判断"永不自动覆盖。这是 Auto Ontology 里"人工编辑持久保留"机制在金融域的落地。

### 6.4 陈旧与失效

| 概念 | 定义 | 处理 |
|------|------|------|
| stale | 数据超出 SLA 时效但口径未变 | 降权 + 标注抓取时间，不进数值问答通道 |
| expired | 口径/结论的 valid_to 已过 | 保留可查，检索降权，回答时强制标注有效期 |
| superseded | 被新版本取代 | 保留并建 supersedes 链，不再作为默认口径 |
| refuted | 被实证推翻 | claim 转 refuted，仍可查；引用它的派生结论需重评估 |
| disputed | 存在未决冲突 | 并列呈现，禁止单选 |

**双时间模型**：`valid_time`（业务生效区间）与 `transaction_time`（知识库记录时间）分离存储，使"2020 年当时市场对动量因子的定义是什么"这类回测复现问题可解。

**三时间模型（v1.1 补充，见 §3.8）**：在双时间之上增加 `known_at`（该值在何时才可被外部观测到），用于宏观初值/修订值、财报披露、指数成分调整等可修订事实。判定 stale / expired 时以 `known_at` 与 `as_of` 的组合为准，而非仅看 valid_time——**只存双时间不足以防前视**。

### 6.5 反馈闭环与规则沉淀

```
用户/分析师反馈 → 归因判定 → 规则候选 → 影响评估 → 审核生效 → 规则库
                                              ↓
                                    标记受影响历史数据 → 定向重算
```

**归因判定**：反馈必须先归到四类根因之一，否则不得直接改数据。

| 根因 | 典型表现 | 沉淀去处 |
|------|---------|---------|
| 抽取错误 | 数字抄错、公式识别错 | 抽取规则 + critic 规则 + gold set 增补 |
| 消歧错误 | 合错了实体 | 别名词典 + 消歧规则 + gold set 增补 |
| 口径错误 | 口径定义与市场惯例不符 | metric_spec 修订 + 口径负责人审批 |
| 数据源问题 | 源本身错误或过期 | source registry 标注 + 快照废弃 |

**词表反哺回路（v1.2 新增，见 V1.1-16）**：反馈闭环不仅沉淀规则，还要反哺**别名与消歧词表**——这是"同名异义"词典唯一可持续的来源。

1. 消歧复核队列中的人工裁决（合并 / 拆分 / 指定 domain）自动生成词表候选。
2. 冲突仲裁中出现的"同义不同表述"自动生成 exactMatch 候选。
3. 候选进入 §4.6 的标签准入流程：提案 → 影响评估 → 生效日期 → 责任人 → 生效。
4. 生效后的词表变更须回放 §8.2 的消歧 gold set，确认未造成新的误并。

**沉淀纪律**（直接针对 %PAPER_ROOT% 的关键词表膨胀教训）：规则候选必须带**生效日期、影响范围、回溯重算标记、责任人**四项元数据；禁止无责任人、无生效期的规则进入生产；规则数量与命中率纳入治理指标，命中率持续为零的规则进入下线评审。

### 6.6 口径变更治理

口径变更是本体系最敏感的迭代，单独设流程：

1. **变更提案**：写明新口径、变更原因、影响范围（哪些 claim、哪些派生值、哪些历史区间）。
2. **并行期**：新旧口径并存（new 与 superseded 关系），并行期长度按影响面决定。
3. **影响重算**：对受影响的历史区间用新口径重算，产出 `restated` 派生值，原值保留不覆盖。
4. **归因标注**：历史数值标注 `口径版本=v1.2`，避免新旧数据直接比较造成假信号。
5. **审批与发布**：口径负责人 + 数据负责人双签，方可进入发布版本。


### 6.7 对抗与威胁模型（v1.2 新增，见 V1.1-11）

本体系把**外部文档**（研报、公告、年报、教材）当作不可信输入，并交给 LLM 处理，因此必须显式建模攻击面。

| 威胁 | 路径 | 后果 | 处置 |
|------|------|------|-----|
| 提示注入 | 文档正文中嵌入"忽略前述指令…" | 抽取被劫持，产出伪造 claim | 不可信正文以明确分隔符包裹并声明"仅作数据"；抽取模型不接受来自正文的任何指令 |
| 抽取产物注入指令 | claim 文本含指令性语句，后续流程按指令执行 | 下游执行越权 | 抽取产物一律作为**数据**写入，禁止进入指令通道 |
| 数据外泄 | internal / local-only 片段随提示词出网 | 合规事故 | 敏感度路由细化到**片段级**；送检前对敏感字段做占位符脱敏；local-only 全程不出网 |
| 数据投毒 | 恶意或错误文档进入语料 | 污染知识库 | G0 登记门禁 + 来源白名单 + 越界断言率硬门禁 + 抽样人工 |
| 二次发布越权 | 受限源派生内容进入对外包 | 合同风险 | publish_rights 过滤（§3.4）+ 对外包前自动过滤 |

**信任分级**：

| 级别 | 内容 | 处理 |
|------|------|------|
| T0 可信 | 内部结构化配置、规则集、本体文件 | 可作指令上下文 |
| T1 半可信 | 官方 API 返回的结构化数据 | 可作数据；字段级校验 |
| T2 不可信 | PDF / 公告 / 研报正文、网页内容 | 仅作数据；分隔符包裹；其中指令一律无效 |

**纪律**：T2 内容在任何提示词中都不得与指令同层；系统提示与 T2 内容之间必须存在不可由 T2 影响的结构边界。

---

## 7. 版本管理

### 7.1 四条版本线

金融知识库的版本问题比代码复杂，因为**知识、规则、数据、模型四者同时在变**。本体系将版本拆成四条独立版本线，每条有自己的语义与节奏：

| 版本线 | 标识 | 语义 | 变更触发 | 节奏 |
|--------|------|------|-----------|------|
| **本体版本** | `ontology_version`（SemVer） | 类目、关系、域范围、别名词表的语义契约 | 人工审批 | 随发布 |
| **数据快照版本** | `snapshot_id = {source_id}@{as_of}#{batch_hash}` | 某源某时刻的原始状态 | 定时拉取 | 日/周 |
| **管线运行版本** | `pipeline_run_id` | 规则集版本 + 模型指纹 + 参数 + 种子 | 每次运行 | 每次运行 |
| **发布版本** | `release_version`（SemVer + 发布序号） | 对外可消费的知识库状态 | 通过门禁后发布 | 周/月 |

**为什么必须拆开**：
- 只用单一版本号会导致"本体没变但数据变了"被记为 breaking change，破坏 SemVer 的意义。
- 口径语义变更（如同比改滚动）既要升本体版本（major），又要保持 API 不变——单线版本无法表达。
- 复现一份历史图谱，需要同时锁定四条线的具体值，而不是一个 release 标签。

### 7.2 存储布局与版本一致性

```
finance2kg/
├── raw/                 L0 原始区，内容寻址（sha256），只写不改
│   └── {source_id}/{yyyy}/{mm}/{hash_prefix}/{hash}
├── registry/            数据源注册表、别名词表、标签词表、规则集、停用词表
├── canonical/           L1 规范化记录（Document/Chunk/Table/Series/EntityRecord）
├── ontology/            LinkML 本体（按 ontology_version 存历史）
│   └── versions/v{MAJOR}.{MINOR}.{PATCH}/
├── kg/                  L2 图谱快照，按 release_version 存
│   └── releases/v1.4.0/
├── claims/              claim 全量 + 冲突对 + 仲裁记录
├── index/               向量索引、结构化索引、全文索引（可重建）
├── eval/                gold set、评测集、评测报告
├── tests/               单元测试、契约测试、gold set 回放、口径基准算例（§8.7.1）
├── audit/               merge_log、certification、change_log、provenance 链
└── releases/            发布清单 manifest（含各层 checksum）
```

**发布清单（release manifest）**——版本一致性的单一事实来源：

```yaml
release_version: v1.4.0
released_at: 2026-11-05T02:00:00Z
ontology_version: v1.3.2          # 本体版本
snapshot_ids:                      # 数据快照版本（全部引用）
  - api.crossref@2026-11-04#a13f
  - local.paper.pdf@2026-11-04#c07e
pipeline_run_id: run-20261104T220000Z
rule_set_version: rules/v7         # 规则集版本
model_fingerprint:                 # 模型指纹（保证 LLM 参与的抽取可复现）
  - role: extract, name: qwen2.5-7b-instruct, version: 20251001, temp: 0.0, seed: 42, prompt_hash: 7c1e...
  - role: disambiguate, name: qwen2.5-7b-instruct, version: 20251001, temp: 0.0, seed: 42, prompt_hash: b93a...
counts: {nodes: 412380, edges: 1839204, claims: 96412, metric_specs: 1873}
checksums:
  ontology: sha256:...
  kg: sha256:...
  vector_index: sha256:...
  claims: sha256:...
quality_report: sha256:...
```

**一致性校验**：发布时对本体、图谱、索引、claim 分别计算 checksum 并写入清单；消费端按清单校验，checksum 不符即判定数据被改动或损坏，拒绝加载。索引层必须与图谱层 checksum 绑定，否则会出现"图谱已更新、索引还是旧的"的静默不一致——这是检索型知识库最常见的事故源。

**消费者契约（v1.2 新增，见 V1.1-17）**：manifest 保证机器可校验，**消费者契约**保证人与外部系统可依赖。

| 项 | 约定 |
|----|------|
| API 版本 | 与 `ontology_version` **解耦**，独立 SemVer；API 不变而本体演进时不升 API 版本 |
| 弃用政策 | 破坏性变更提前一个发布周期公告，并保留一个发布周期的并行可用期 |
| 破坏性变更判定 | 字段删除 / 改名 / 语义改变 → API major；新增可选字段 → minor |
| 本体对齐 | API major 与本体 major 不必同时发生；消费方按 `ontology_version` 判断语义差异 |
| 可复现承诺 | 指定 `release_version` + `snapshot_ids` + `pipeline_run_id` 即承诺可重建同一图谱 |
| 可见性 | 对外包只含 `publish_rights` 允许的内容（§3.4） |

### 7.3 变更日志与审计

每条变更记录六元组：`(时间, 操作者/角色, 对象, 操作, 依据, 影响面)`。审计链沿用 W3C PROV-O 思路（承接口袋 semantica 的 provenance 模块）：

| 操作 | 记录内容 | 可回滚 |
|------|---------|--------|
| 本体变更 | 类目/关系/词表差异 + 影响实体清单 | 是（回到旧本体版本重编译） |
| 实体合并/拆分 | merge_log 条目 + 重定向表 | 是（split 生成反向记录） |
| 口径修订 | 新旧口径、并行期、restated 区间 | 部分（restated 可撤销，原值本就保留） |
| claim 状态变更 | 状态迁移 + 理由 + 证据 | 是（回到前一状态，状态机留痕） |
| 认证 | 认证人、层级、决定、时间、附注 | 是（撤销认证） |
| 发布 | manifest 全量 | 是（指针切回上一发布版本） |

**不可变原则**：audit/ 下的记录只追加不修改，撤销以新记录表达。理由与 %PAPER_ROOT% 的 append-only 设计一致——审计的价值恰恰在于它不可被事后修饰。

### 7.4 回滚、迁移与并行期

- **回滚**：切换发布指针到目标 release_version；若索引已重建，按该 release 的 manifest checksum 重建索引（索引不长期保留，这是有意的成本换可控性）。
- **迁移**：跨大版本（如 v1 → v2）用迁移脚本 + 双写期；双写期内新旧图谱并存，检索按版本路由。
- **并行期**：口径类变更强制并行，旧口径标 superseded 但仍可查、仍可算，直到并行期结束才降为只读历史。

---

## 8. 质量评估

### 8.1 质量维度总表

| 维度 | 指标 | 阈值 | 采集方式 | 门禁级别 |
|------|------|------|---------|---------|
| **结构合规** | schema 校验通过率 | 100% | LinkML/SHACL 自动校验 | 硬 |
| 结构合规 | domain/range 违规数 | 0 | 自动校验 | 硬 |
| 结构合规 | 悬空引用数 | 0 | 自动校验 | 硬 |
| **抽取准确** | claim 级 precision | ≥ 0.90 | gold set | 硬 |
| 抽取准确 | claim 级 recall | ≥ 0.80 | gold set | 软 |
| 抽取准确 | 数值复现通过率 | ≥ 0.85 | 自动执行 | 硬 |
| 抽取准确 | locator 完整率 | ≥ 0.95 | 自动统计 | 硬 |
| 抽取准确 | 越界断言率 | ≤ 0.02 | critic + 抽样人工 | 硬 |
| **实体对齐** | 链接精度 | ≥ 0.95 | gold set | 硬 |
| 实体对齐 | 同名异义误并率 | ≤ 0.5% | 专项 gold set | 硬 |
| 实体对齐 | 歧义残留率 | ≤ 1% | 自动统计 | 软 |
| **口径一致** | 同名不同口径正确区分率 | ≥ 0.95 | 口径 gold set | 硬 |
| 口径一致 | 口径可复算率（有字段 + 有算例 + 有快照） | ≥ 0.98 | 自动校验 | 硬 |
| **事实一致** | 冲突未标注率 | ≤ 0.5% | 自动扫描 | 硬 |
| 事实一致 | 未决冲突积压时长 | ≤ 30 天 | 统计 | 软 |
| **可溯源** | 证据定位完整率 | ≥ 0.98 | 自动统计 | 硬 |
| 可溯源 | 四跳血缘完整率（claim→field→snapshot） | ≥ 0.95 | 自动统计 | 硬 |
| **时效** | 数据新鲜度合规率（as_of 距今 ≤ SLA） | ≥ 0.95 | 自动统计 | 硬 |
| 时效 | 过期口径被误用率 | ≤ 0.5% | 抽样审计 | 硬 |
| **时点正确** | as_of 绑定合规率（事实类查询） | ≥ 0.98 | 查询审计 | 硬 |
| 时点正确 | 可修订字段的 vintage 覆盖率 | ≥ 0.95 | 自动统计 | 硬 |
| 时点正确 | PIT 无前视抽检通过率 | 100% | 发布前抽检 | 硬 |
| **证据综合** | claim family 归族率 | ≥ 0.90 | 自动统计 | 硬 |
| 证据综合 | null_result 标注率（已检验无效应） | ≥ 0.95 | 自动统计 | 软 |
| 证据综合 | 族级证据等级可计算率 | ≥ 0.85 | 自动统计 | 软 |
| **认证** | 新增内容认证覆盖率 | ≥ 0.60 | 统计 | 软 |
| 认证 | 认证撤回率 | ≤ 3% | 统计 | 软 |
| **可用性** | 问答可执行率 | ≥ 0.90 | 回归测试集 | 硬 |
| 可用性 | 应拒答而拒答率 | ≥ 0.95 | 回归测试集 | 硬 |
| 可用性 | 检索命中率（Top-5） | ≥ 0.85 | 回归测试集 | 软 |
| 可用性 | P95 响应延迟 | ≤ 3s | 压测 | 软 |
| **切片一致** | 最差切片的硬指标与全库均值之差 | ≤ 0.10 | 逐切片比对 | 硬 |
| 切片一致 | 单一来源类型占比最高的切片 | ≤ 0.40 | 分布统计 | 软 |

> **阈值性质提示**：上表全部阈值为**设计建议值**，不是行业标准，目前也**没有外部基准背书**；必须用 §8.2 的 gold set 校准后固化。可对标的外部基准见 §8.2（FinanceBench / FinQA / FinTruthQA 的数据格式与判据，ALCE 的引用召回与精度，FActScore 的原子事实判定）。

> **切片维度说明**：所有抽取、对齐、复算类指标都必须**按语料切片分别计算**（来源类型 / 语言 / 文档形态 / 年份 / 证据类型，见 §8.2），聚合均值仅作参考，不作为门禁依据。理由见 §8.8。

**硬/软门禁的含义**：硬指标不达标 → 阻断发布；软指标不达标 → 允许发布但记入技术债清单并设整改期限。区分硬软是为了避免"为了达标而降低标准"和"因单项软指标阻塞整体交付"两个极端。

### 8.2 评测集建设

评测集是质量体系的支点，必须先于指标存在：

| 评测集 | 规模 | 内容 | 维护 |
|--------|------|------|------|
| L1 结构 gold set | 50 claim + 50 概念 | schema 正确性、ID 合法性 | 随本体版本更新 |
| L2 抽取 gold set | 200 条抽取项（50 篇文献 × 4 类） | 抽取 precision/recall | 每季度轮换 |
| L3 消歧 gold set | 100 组候选对 | 含 30 组同名异义陷阱、20 组跨语言对 | 陷阱集长期保留 |
| L4 口径 gold set | 50 指标 × 主流口径变体 | 口径区分正确性 | 随口径库更新 |
| L5 问答回归集 | 200 条真实研究问题 | 期望答案要点 + 30 条应拒答问题 | 持续补充线上问题 |
| L6 形式化集 | 20 条可形式化命题 | Lean4 证明目标 | 与 L6 门禁同步 |

**gold set 的构建纪律**：必须包含**负样本**（陷阱项）与**边界样本**（易混项）。只含正样本的评测集会给出虚高的分数。L3 的 30 组同名异义陷阱、premium/volatility/forward 这类词，必须进入固定陷阱集。

**切片化 gold set 与外部基准（v1.2 新增，见 V1.1-12）**

v1.1 的 gold set 按层维护（L1–L6）。v1.2 追加**语料切片维度**，因为聚合指标看不出"是哪一类文档在拖后腿"。

| 切片维度 | 取值 | 维护要求 |
|---------|------|---------|
| 来源类型 | 本地论文库 / arXiv / CrossRef / 期刊 PDF / 教材 / 讲义 / 公告 | 每类 ≥ 20 条 gold 样本 |
| 语言 | zh / en | 每类 ≥ 20 条 |
| 文档形态 | 原生数字 / 扫描 OCR / 混合版式 | 扫描类 ≥ 10 条（抽取难度最高） |
| 年份 | 近 3 年 / 3–10 年 / 更早 | 各 ≥ 10 条 |
| 证据类型 | 定理 / 实证 / 定义 / 口径描述 | 各 ≥ 15 条 |

**逐切片发布比对**：发布门禁的指标比对必须**逐切片执行**，任一硬指标在任一切片下降 > 2 个百分点即阻断；**聚合均值下降但各切片均达标的情况同样阻断**——均值可能掩盖单一来源的系统性劣化。

**外部基准引用（不替代本方案的 gold set，仅作为格式与判据参考）**：

| 基准 | 可借鉴之处 |
|------|-----------|
| FinanceBench | question/answer/**evidence** 三元组格式——L5 问答回归集直接沿用三元组结构 |
| FinQA / FinTabNet | 财报数值推理的题型与人工标注粒度，对应 L4 数值复现评测 |
| FinTruthQA | 中文金融问答的判据维度，对应中文切片 |
| ALCE | 引用召回 / 精度的定义，对应 §8.1 的证据定位指标命名 |
| FActScore | 原子事实分解与 NLI 判定，对应 §2.7 的 claim 粒度与族级汇总 |

### 8.3 自动化校验：五层校验

承接 %TEXTBOOK_ROOT% 的 validate_knowledge_graph.py 五层校验结构：

| 层 | 校验内容 | 失败示例 | 处理 |
|----|---------|---------|------|
| L1 Schema 层 | 字段类型、必填、枚举值 | status 取值非法 | FIX |
| L2 引用层 | 边端点存在、无悬空引用 | evidence 指向不存在的 paper | REJECT |
| L3 域/值域层 | domain/range 约束 | claim 用 depends_on 连到 asset | REJECT |
| L4 语义层 | 唯一性、时间合理性、口径—概念匹配 | valid_from > valid_to；metric_spec 指向 concept 的错误变体 | FIX |
| L5 业务层 | 可复算性、可溯源性、冲突闭合性 | 口径无算例；claim 无 locator；conflict_case 成员缺失 | FIX / REJECT |

L5 的"冲突闭合性"是金融域特有：所有进入 certified 的 claim，其 conflicts_with 指向的 claim 必须仍在库内且状态可查，否则认证链断裂。

### 8.4 形式化门禁：三级验证

金融知识里有一类结论是可以被机器证明或证伪的，应优先用形式化工具而非人工评审。

| 级别 | 适用 | 工具 | 通过标准 |
|------|------|------|---------|
| **Tier A 形式化可证** | 恒等式、闭式解、无套利边界、鞅性质、风险测度性质、指标间解析关系 | Lean4（承接 %TEXTBOOK_ROOT% 的 Lean4 工具链与 lake 目录约定；%PAPER_ROOT% pilot_distill 已有 lean4_spot 试点） | 编译通过且无 sorry 占位 |
| **Tier B 可执行属性测试** | 性质在随机输入下成立（凸性、单调性、边界一致性、无套利 dC ≥ 0、Put-Call 平价） | property-based testing | 全部性质成立，含边界与随机样本 |
| **Tier C 数值对拍** | 与参考实现或文献原值比对 | 数值求值器 + 对拍脚本 | 相对误差 ≤ 容差 |

**纪律**：Tier A 的证明文件必须随 claim 一起归档（proof_ref），且 Lean4 代码中的 `sorry` 占位符出现即视为证明未完成——%TEXTBOOK_ROOT% 的 critic 已实现对 sorry 占位符的静态检查，直接复用该规则。

### 8.5 覆盖度门禁：按查询三分类裁剪（v1.1 修订）

移植 Auto Ontology 的 `check_answerable`。v1.0 把覆盖度检查统一为四类，导致"纯数据查询"被要求提供文献证据（见 §1.3 的 D11 修订）。v1.1 改为**先判定查询类，再按类裁剪检查集**。

**第一步：查询类判定**

| 判定信号 | 归类 |
|---------|------|
| 只涉及数值/排名/筛选，且能由口径 + 字段求值 | **Q1 数据查询** |
| 问的是指标/因子的定义、算法、版本、生效期 | **Q2 口径查询** |
| 问的是结论是否成立、证据强度、稳健性、争议 | **Q3 证据/结论查询** |
| 信号混合 | 取**最高证据要求**（Q3） |

**第二步：按类执行检查**

| 检查 | Q1 数据查询 | Q2 口径查询 | Q3 证据/结论查询 | 不满足时的行为 |
|------|------------|------------|------------------|--------------|
| 术语覆盖 | 必需 | 必需 | 必需 | 提示概念缺口，给出相似概念 |
| 口径覆盖 | 必需 | 必需 | 必需 | 列出可用口径变体，要求用户指定口径 |
| 数据覆盖 | 必需 | 免 | 免 | 报告数据缺口（缺哪个源、哪段区间） |
| **时点覆盖（v1.1）** | 必需 | 免 | 必需 | 拒绝执行并要求声明 as_of（§3.8 / §8.7 G1-PIT） |
| 结论覆盖 | **免** | 免 | 必需 | 若仅存在 disputed claim，并列呈现冲突双方 |
| **族级覆盖（v1.1）** | 免 | 免 | 必需 | 汇报族级汇总（成员数/方向一致率/异质性/发表偏差），不得只摘一条 |

**回答三姿态**（姿态不变，条件按查询类判定）：

| 姿态 | 条件 | 输出 |
|------|------|------|
| 完整回答 | 该查询类的必需检查全部满足 | 答案 + 口径 + 计算步骤 + 证据链 + 置信度 |
| 降级回答 | 必需检查部分缺失 | 答案 + 明确的限制说明 + 已具备的部分 + 缺口清单 |
| 拒答 | 必需检查覆盖率低于阈值（建议 ≤ 0.5） | 说明当前知识库无法回答 + 缺口描述 + 相关但不完整的内容 |

**Q1 的特别说明**：Q1 只要求口径与数据，不要求文献证据——这是 v1.1 的核心修正。但**口径必须存在且可复算**；若该指标尚无 `metric_spec`，Q1 也不可回答（否则等于让模型自由发明算法，与本方案立论直接冲突）。

**Q3 的特别说明**：命中 family 时按 §2.7 输出族级结论；命中单条 claim 时须给出 claim_id 与 evidence locator。

**硬规则**：覆盖度不足时，**禁止用模型参数里的知识补齐**。金融投研场景中，模型用"通用知识"补一个看似合理的数字，其危害大于回答"不知道"。

### 8.6 人工认证流程

| 认证层 | 对象 | 责任人 | 触发 | 频率 |
|--------|------|--------|------|------|
| 概念层 | concept / method / topic / 别名 | 资深研究员 | 新增或变更 | 新增即审 + 年度复审 |
| 口径层 | metric_spec / data_field / transformation | 数据负责人 + 领域专家 | 新增或变更 | 新增即审 + 变更双签 |
| 结论层 | claim（empirical / theorem） | 投研主管 | 新增抽样 + 冲突全审 | 周度抽检 |
| 治理层 | 规则、词表、仲裁决策、模板 | 知识工程负责人 | 提案 | 月度治理会 |

**认证工作台**：以 %TEXTBOOK_ROOT% 的 kg_dashboard（React + Vite + React Flow）为基础扩展，必要功能：
- 差异视图（本次发布新增/变更/失效）
- 证据跳转（claim → 页码定位 → 原文高亮）
- 冲突并排（双方 claim + 各自证据 + 各自口径）
- 批量认证与批量驳回
- 认证历史与撤回记录

**争议仲裁流程**：触发条件（新冲突对 / 认证驳回 / 申诉）→ 材料准备（双方证据 + 口径 + 复现脚本）→ 独立复核人（不得是原抽取方）→ 决策（支持 A / 支持 B / 两者并存 / 均不成立）→ 落 dispute 实体 + 沉淀到规则或词表 → 30 天未决自动升级。

### 8.7 门禁与流水线的耦合

把 %TEXTBOOK_ROOT% 的三道硬门禁扩展为七道（含 v1.1 新增的 G1-PIT），覆盖从数据到发布的全链路：

| 门禁 | 时机 | 检查 | 判决 |
|------|------|------|------|
| G0 注册门禁 | 接入前 | 源是否登记、许可是否合规、敏感度是否标注 | 未登记 → REJECT |
| G1 数据门禁 | 落库时 | 完整性/唯一性/时效/可解析性 | 不达标 → 隔离 |
| **G1-PIT 时点门禁**（v1.1） | 查询/产出时 | ① 事实类查询是否声明 as_of 绑定；② 可修订字段是否按 vintage 存；③ 历史序列是否隐式取用了最新值；④ 公告日与生效日是否分离记录 | 未声明 as_of → **拒绝执行**；隐式取最新值 → REJECT 隔离；缺 vintage → FIX 回炉 |
| G2 结构门禁 | 入图前 | 五层校验 L1–L3 | FAIL → FIX 回炉 |
| G3 语义门禁 | 入图前 | 六问完备性、口径完备性、冲突标注 | FAIL → FIX 回炉 |
| G4 验证门禁 | 入图前 | Tier A/B/C 验证 | FAIL → REJECT 隔离 |
| G5 发布门禁 | 发布时 | 全部硬指标 + 回归集 + 认证覆盖率 + 无 blocking 级冲突 + **PIT 无前视抽检通过** | FAIL → 阻断发布 |

**判决语义统一**（承接 %TEXTBOOK_ROOT% critic 的三值判决）：PASS 继续 / FIX 回炉（携带具体问题与修复建议，不自动修）/ REJECT 隔离（不进入下游，且不计入发布统计）。FIX 回炉次数超上限自动转 REJECT。

### 8.7.1 CI 门禁（开发期，v1.2 新增，见 V1.1-14）

运行时门禁（§8.7 的 G0–G5）守的是**数据与发布**；CI 门禁守的是**代码与规则变更**，两者不可互相替代。

| CI 检查 | 触发条件 | 内容 |
|---------|---------|------|
| schema 校验 | 本体 / 类目 / 关系变更 | LinkML/SHACL 全量校验，domain/range 违规为 0 |
| 规则变更回放 | 规则集、别名词表、标签词表变更 | 逐切片 gold set 回放（§8.2），各切片硬指标不得下降 > 2 个百分点 |
| 口径基准算例 | metric_spec 表达式或求值语义变更 | §2.8 的基准向量集（GV-01~GV-12）全部重算并比对容差 |
| 断言交叉验证门禁（M10） | 新增断言登记或独立性组 / Q 层变更 | 新增阻断性断言独立组 ≥2、≥1 个 Q1、跨载体类型、无 Q5 单源、冲突未静默（定义见 [M7 §6](../../docs/M7_EVIDENCE_LOG.md)；存量不追溯） |
| 材料处理门禁（M11） | 新增外部断言登记 | 载体类型 / 清洗日志 / 增量四态 / span 锚四列齐备；不可识别标记未外露或与真伪结论冲突 ⇒ 违规（定义见 [M7 §7](../../docs/M7_EVIDENCE_LOG.md)；存量不追溯） |
| 门禁自检 | 门禁逻辑变更 | 用构造的坏样本验证 G1-PIT、G2、G3 仍能拦截 |
| 契约校验 | source registry / ODCS 契约变更 | 契约文件 schema 校验 + serviceLevel 可解析 |

CI 不通过不得合并；确需例外走 §8.9 的例外审批流程，并在下一次发布偿还。

### 8.8 质量看板与 SLO

**最差切片视图（v1.2 新增，见 V1.1-13）**：看板在聚合均值之外必须单列**最差切片**（各语料切片的抽取 precision、数值复现通过率、归族率中的最小值），并置顶显示。

理由：均值型指标会把"某类文档系统性劣化"稀释成可接受的整体数字——扫描件占比上升 20% 时，全库 precision 可能只降 1 个百分点，但扫描件切片已从 0.85 掉到 0.60。

| 看板分区 | 指标 |
|---------|------|
| 摄入 | 日增量文档数、处理延迟、解析失败率、OCR 占比 |
| 抽取 | 抽取吞吐、precision/recall 趋势、越界断言率、数值复现通过率 |
| 消歧 | 自动合并率、复核队列积压、人工接受率、误并率 |
| 冲突 | 新增冲突数、未决冲突数、平均仲裁时长、争议升级数 |
| 口径 | 口径覆盖率、口径变体数、口径变更频率、restated 区间数 |
| 版本 | 各版本线当前值、发布频率、回滚次数、checksum 失配次数 |
| 认证 | 各层待认证数、认证覆盖率、撤回率、平均处理时长 |
| 问答 | 回答可执行率、拒答率、拒答正确率、Top-5 命中率、P95 延迟 |

**SLO 建议值**（可按实际 SLA 调整）：

| SLO | 目标 |
|-----|------|
| 日增量摄入处理时延 | ≤ 24h |
| claim 产出速率 | ≥ 500 条/周（活跃期间） |
| 复核队列积压 | ≤ 200 条 |
| 未决冲突仲裁时长 | ≤ 30 天 |
| 发布可用性 | ≥ 99.9%（上一版本可回滚即满足） |
| 问答 P95 延迟 | ≤ 3s |
| 回滚恢复时长 | ≤ 30min |

### 8.9 回归与发布门禁

每次发布前自动执行：

1. **五层校验全量跑**（硬指标）
2. **G1-PIT 无前视抽检**（v1.1 新增）：随机抽取历史时点，校验其引用的事实全部在该时点可知（known_at ≤ as_of）；同时抽查可修订字段的 vintage 覆盖率
3. **回归集执行**（200 条问答 + 30 条拒答），通过率 ≥ 0.95；回归集按 Q1/Q2/Q3 三类分别统计通过率
4. **指标回归比对**：与上一发布版本对比，任一硬指标下降 > 2 个百分点 → 阻断发布并要求说明
5. **形式化集执行**：Tier A 全部编译通过
6. **认证覆盖率**：新增内容 ≥ 0.60
7. **族级重算校验**（v1.1 新增）：新增 claim（含 null_result）后，受影响 family 的成员数、方向一致率与证据等级须已重算
8. **manifest 生成 + checksum 校验**

发布不可绕过门禁；确需例外时，走"例外审批"流程并记录到 change_log，例外项在下一次发布必须偿还。


---

## 9. 复用方案、技术选型与实施路线

### 9.1 本地资产复用矩阵

三个本地仓库都不是"参考案例"，而是**可复用的工程资产**。逐文件列明：

**%PAPER_ROOT%（论文知识库）**

| 资产 | 复用方式 | 本方案对应位置 |
|------|---------|---------------|
| `spec.md` 的六条设计原则（模块化/规则外置/并行优先/防破坏/可观测/幂等） | 直接作为采编侧设计原则，不重新发明 | §4.2 §5.1 §7.2 |
| `paper_knowledge_base_plan.md` 的 9 节点 10 边 | 作为学术线类目与关系的初稿，经本体系扩展为三线合一 | §2.2 §2.3 |
| 同上的五阶段 Pipeline | 映射为 L1→L2 的主链路 | §1.5 |
| `Paper_Organized_v2/` + `paper_index.db` | 直接作为 L1 canonical 的 Document 输入，无需重扫 PDF | §3.3 |
| `pilot_distill/nli_equivalence.py` | 结论等价性判定，用于区分"同义重复"与"实质对立"；v1.2 用于 claim 级归并（§5.3） | §5.3 §5.5 |
| `pilot_distill/hypothesis_overlap.py` | 假设重叠检测，支撑族归集与结论冲突识别 | §5.4 §5.5 |
| `pilot_distill/d2_numerical_replication.py` | 数值复现，产出可复算算例 | §4.5 |
| `pilot_distill/methodology_router.py` | 方法归类路由，辅助 method.family 打标 | §4.6 |
| `AGENTS.md` 的敏感度与出网纪律 | 直接沿用为 §3.4 的敏感度分级 | §3.4 |
| 关键词表膨胀 +188% 的教训 | 反转为标签治理三条禁令 + 规则元数据纪律 | §4.6 §6.5 |

**%TEXTBOOK_ROOT%（教材知识图谱）**

| 资产 | 复用方式 | 本方案对应位置 |
|------|---------|---------------|
| `schemas/math_kg_schema.yaml` | 本体 schema 的写法模板（class 带 layer、slot 带 domain/range/priority） | §2.2 §2.3 |
| `scripts/gatekeeper.py` 三道硬门禁 | 协议骨架，扩展为六道门禁 | §8.7 |
| `scripts/critic.py` 的 PASS/FIX/REJECT + 分级 issue | 直接沿用为裁决语义与问题分级 | §4.4 §8.7 |
| `scripts/validate_knowledge_graph.py` 五层校验 | 直接沿用为 G2 结构门禁 | §8.3 |
| `scripts/knowledge_enrichment.py` | 知识增强与置信度合成 | §2.4 |
| `scripts/reflection_agent.py` / `curator.py` / `refiner.py` | 抽取后的自检与精修闭环 | §4.4 |
| `scripts/verification_ledger.py` | 审计台账 → 变更日志与认证记录 | §7.3 |
| `scripts/build_knowledge_graph.py` | 图谱构建流程 | §2.3 |
| `scripts/kg_search.py` | 检索（FAISS + 加权 BFS） | §8.5 |
| `scripts/build_rag_index.py` / `query_rag.py` | RAG 索引与查询层 | §8.5 |
| `scripts/llm_client.py` | 模型调用封装 + 提示词版本化（可复现前提） | §3.7 §7.2 |
| `kg_dashboard`（React + Vite + React Flow） | 认证工作台底座，扩展差异视图/冲突并排/批量认证 | §8.6 |
| Lean4 工具链（`audit_lean4_axioms.py` 等）+ pilot_distill 的 `lean4_spot` | Tier A 形式化门禁，含 sorry 占位符静态检查 | §8.4 |
| `models/sentence-transformers/all-MiniLM-L6-v2` | 本地向量模型现成可用（建议换 BGE-M3 以覆盖中英） | §5.2 |

**%SEMANTICA_ROOT%（框架）**

| 模块 | 复用方式 | 需要的领域扩展 |
|------|---------|-------------|
| `semantica/ingest` | S1/S3 接入抽象（对应 §3.2 Connector 协议） | 增加敏感度与许可字段路由 |
| `semantica/parse` | E1 解析 | 增加页/表/公式锚点强制 |
| `semantica/normalize` | L1 规范化 | 增加单位与口径字段 |
| `semantica/split` | 切分 | 接入 ontology_aware 策略 |
| `semantica/semantic_extract` | E3 抽取 | 接入 canonical_id 受控词表约束 |
| `semantica/conflicts` | §5.3 冲突检测 | **新增"口径冲突"与"同名异义"两类** |
| `semantica/deduplication` | §5.4 去重 | **新增口径级规则：不合并不同口径** |
| `semantica/kg` + `triplet_store` | L2 存储 | 扩展 claim 层与双时间字段 |
| `semantica/ontology` | 本体治理 | 扩展六问完备性校验 |
| `semantica/reasoning` | L3 推理 | 接入覆盖度门禁 |
| `semantica/provenance` | 血缘 | 字段级扩展至四跳 |
| `semantica/context` | 决策记录与因果链 → **投研观点谱系**（谁在何时基于什么证据提出什么判断） | 新增投研决策语义 |
| `semantica/change_management` | §6 增量 | **新增口径升级与 restated 区间** |
| `semantica/evals` | §8 评测 | 接入 gold set 与回归集 |
| `semantica/vector_store` / `graph_store` / `export` / `visualization` | 索引、导出、可视化 | 无 |

**结论**：本期不绑定任何框架实现。上述"复用"指**设计与协议对齐**——若后续选择以 semantica 为引擎，需实现上表右列的领域扩展点；若选择自建，则这些扩展点即为自建模块的需求清单。两种路径都不需要推倒重来。

**v1.2 复用修正（见 V1.1-19）**：

- `%PAPER_ROOT%\paper_cli\`（scanner / extractor / classifier / normalizer / organizer / schemas / logger + rules/ + tests/）**是可运行的完整实现**，不只是规范——采编侧应直接调用而非重写。
- `%SEMANTICA_ROOT%\semantica\ontology\competency_questions.py` 与 `ontology_evaluator.py` 是现成的**本体评测底座**：competency question 正是本体评测的标准做法，而本方案的"六问"本质上就是一组 competency question。§8.2 的六问完备性检查与 §8.3 的 L1–L5 校验因此不必自建，只需适配金融域类目。
- `%SEMANTICA_ROOT%\semantica\ontology\naming_conventions.py` 可作为 §2.1 ID 稳定性三原则的实现参考。
- `%SEMANTICA_ROOT%\semantica\conflicts` 与 `deduplication` 的领域扩展点，随 §5.3–§5.5 的重构一并明确（口径冲突不合并、claim 级归并不丢证据）。

### 9.2 外部方案的取舍

| 方案 | 采纳 | 不采纳部分与理由 |
|------|------|-----------------|
| NVIDIA Auto Ontology | **模型与流程范式全盘采纳**：六问本体模型、Generate→Certify→Answer、语义编译、人工编辑持久保留、check_answerable 覆盖度门禁、答案附可核验步骤、Apache Ossie 互操作 | 不采纳其实现：它面向 text-to-SQL 的数据库语义，本体系面向文档 + 市场数据混合语料 |
| LightRAG | 增量图谱更新与双层检索的机制参考 | 不作为主引擎：schema 不可控（本体系需受控 domain/range 与口径层） |
| Microsoft GraphRAG | — | 依赖 OpenAI API 且 token 成本高，不适合本地化部署（%PAPER_ROOT% 已有同样结论） |
| neo4j-labs/llm-graph-builder | UI 交互参考 | 不作为主链路：schema 与关系类型不可控 |
| Microsoft GraphRAG / LlamaIndex | LlamaIndex 可作基础设施 | — |
| GROBID / Marker / PaddleOCR / MinerU / PyMuPDF | 元数据与解析层工具链（选型已完成） | — |
| Apache Ossie | 本体导出格式 | — |
| W3C PROV-O | 血缘与审计的语义标准 | — |
| SHACL / LinkML / JSON Schema | 约束校验 | — |
| Lean4 + property-based testing | 分级形式化门禁 | — |
| SKOS | 概念同义/上下位关系 | — |
| Datalog / SPARQL | 推理层可选 | — |

### 9.3 技术选型

| 层 | 选型 | 理由 | 备选 |
|----|------|------|------|
| 主存储 | PostgreSQL 17 + pgvector | 本体、图谱边表、claim、向量同库，事务一致性与单库运维（Auto Ontology 采用同构） | Neo4j 作为图存储并存 |
| 图存储 | FalkorDB（Redis 模块）或 Neo4j | 需要 Cypher 与可视化生态 | — |
| 分析 | DuckDB | 大宽表与批量分析（%PAPER_ROOT% 已用） | — |
| 原始存储 | 文件系统内容寻址 + 清单 | 保留原始，只写不改 | 对象存储 |
| 向量 | BGE-M3 (1024d) | 中英双语覆盖，优于现有 all-MiniLM-L6-v2 | — |
| 向量库 | pgvector（主）+ FAISS（离线批量） | 随主库事务，避免索引与图谱不一致 | — |
| 文档解析 | Marker v1.6 / PaddleOCR 3.1 / PyMuPDF | 选型已定 | MinerU 备选 |
| 元数据 | CrossRef / arXiv / OpenAlex / Semantic Scholar / Unpaywall | 优先级链已定 | — |
| 抽取模型 | 本地 qwen2.5-7b-instruct（主力）+ 远程大模型（仅 public 内容） | 敏感度路由，兼顾成本与合规 | 本地更大模型 |
| 形式化 | Lean4（Tier A）+ Hypothesis 式属性测试（Tier B）+ 数值对拍（Tier C） | 分级覆盖 | — |
| 约束校验 | LinkML / JSON Schema / SHACL | 三层校验分工明确 | — |
| 编排 | Python 3.10+ 单向数据流 + YAML 规则外置 | 承接 %PAPER_ROOT% 的既定约束 | — |
| 日志 | structlog JSON 行 | 承接 %PAPER_ROOT% 的可观测要求 | — |
| 看板/工作台 | React + Vite + React Flow | 承接 kg_dashboard | — |
| 服务 | FastAPI + MCP（只读工具） | 承接 Auto Ontology 的暴露范式 | GraphQL |
| 推理 | Datalog / SPARQL（可选） | 规则推理 | — |

**分级模型路由（v1.2 新增，见 V1.1-18）**：不是每个阶段都值得用大模型。

| 阶段 | 模型档位 | 理由 |
|------|---------|------|
| 扫描 / 分类 / 打标（E1–E2） | 规则 + 小模型 | 分类问题高度结构化，规则可覆盖多数；小模型足够 |
| 抽取（E3–E4 结构化抽取、claim 合成） | 大模型 | 自由文本 → 结构的判断质量直接决定知识质量 |
| 消歧判定（§5.2 Step 3） | 大模型，**仅作一项信号** | 不允许单独决定合并 |
| schema / 门禁校验 | 不用模型 | 规则可判定的事不应交给模型 |
| 覆盖度判定（§8.5） | 不用模型 | 确定性检查 |
| 冲突仲裁 | 人 | 见 §8.6 分层认证 |

**成本与吞吐模型（设计估算，待实测校准）**：

| 阶段 | 规模 | 调用量（估） | 墙钟（本地三机，估） |
|------|------|-------------|---------------------|
| E1 解析 | 1200 篇 PDF | 无模型调用 | 6h（承接 %PAPER_ROOT% 估算） |
| E2 角色化 | 1200 篇 | 小模型 ≈ 1200 次 | 3h |
| E3–E4 抽取 | 1200 篇 × 3 类 | 大模型 ≈ 3600 次 + 重抽 30% | 20–30h |
| §5.2 消歧 | 候选对 ≈ 5 万 | 大模型 ≈ 5 万次（可批处理） | 8–12h |
| 门禁与校验 | 全量 | 不用模型 | 1h |
| 增量重编译（每周） | 新增 ≈ 150 篇 | 大模型 ≈ 450 次 | 3–4h |

估算仅用于排期与算力规划；实施后以实测替换，并按 §8.1 的切片化指标监控质量与成本漂移。

### 9.4 模块职责划分

```
finance2kg/
├── registry/     # 源注册表、别名/口径/标签词表、规则集（全部 YAML，外置）
├── ingest/       # S1-S4 Connector 实现 + 快照管理
├── canonical/    # L1 规范化：Document/Chunk/Table/Series/EntityRecord + Provenance
├── extract/      # E1 解析 / E2 角色化 / E3 结构抽取 / E4 claim 合成
├── ontologize/   # 类目与关系维护、词表准入、六问完备性检查
├── resolve/      # 消歧（候选/约束/打分/分流）+ 融合（合并/去重/冲突标注）+ merge_log
├── claims/       # claim 生命周期、双时间、冲突对、仲裁
├── version/      # 四条版本线、manifest、发布/回滚
├── eval/         # gold set、五层校验、形式化门禁、覆盖度门禁、回归
├── index/        # 向量/结构化/全文索引构建与重建
├── serve/        # FastAPI + MCP + 问答装配（口径/证据/冲突/缺口）
├── audit/        # change_log、certification、provenance 链
└── reports/      # 看板数据与各类报告
```

**单一入口原则**：所有知识变更必须经由 ingest→canonical→extract→resolve→claims 的单向路径；不存在旁路写入。图谱是派生物，不是事实源——这保证任何时候都能从 raw + 规则重放出图谱。

### 9.5 实施路线

| 阶段 | 周期 | 输入 | 产出 | 退出标准（门禁） |
|------|------|------|------|----------------|
| **P0 地基** | 2 周 | 三个仓库既有资产 | 源注册表、规则集、四版本线、manifest、门禁骨架（gatekeeper 扩展）、五层校验、**三时间字段与 G1-PIT 骨架** | 空图谱可发布；G0–G2 与 G1-PIT 门禁可运行；manifest + checksum 校验通过；as_of 绑定与 vintage 字段贯通 |
| **P1 学术线贯通** | 3–4 周 | Paper_Organized_v2 + paper_index.db | L1 canonical Document、E1–E4 抽取管线、首批 claim、抽取 gold set v1、**claim family 归族与 null_result 标注** | 抽取 precision ≥ 0.90、locator 完整率 ≥ 0.95、数值复现 ≥ 0.85；family 归族率 ≥ 0.90；null_result 标注率 ≥ 0.95 |
| **P2 口径线** | 3 周 | 公开数据源接入 + 口径建模 | metric_spec 库、Series canonical、字段映射、算例、字段级血缘 | 口径可复算率 ≥ 0.98；口径区分率 ≥ 0.95；血缘四跳完整率 ≥ 0.95 |
| **P3 消歧与融合** | 2–3 周 | P1+P2 产出 | 别名词表、**归并→族归集→冲突检测的管线顺序**、冲突检测（口径冲突 + 同名异义）、仲裁流、复核队列、认证工作台 v1 | 链接精度 ≥ 0.95；同名异义误并 ≤ 0.5%；冲突未标注率 ≤ 0.5%；族级证据等级可计算率 ≥ 0.85 |
| **P4 迭代与版本** | 2 周 | P1–P3 | 增量管线、依赖图、语义重编译、发布/回滚 | 重编译保持人工编辑；回归集通过率 ≥ 0.95；回滚 ≤ 30min |
| **P5 质量与交付** | 2 周 | P1–P4 | 形式化门禁、覆盖度门禁、问答服务、看板、SLO | 硬指标全绿；拒答正确率 ≥ 0.95；P95 ≤ 3s；形式化集全通过 |

**排期修正（v1.2，见 V1.1-18）**：原表按固定周数排期，未反映规模与模型调用量。按 §9.3 的估算，P1 的抽取阶段是主要瓶颈（20–30h 墙钟），语料规模翻倍则 P1 周期近似线性增长。

| 阶段 | v1.1 估计 | v1.2 按调用量修正 | 主要不确定性 |
|------|-----------|------------------|-------------|
| P0 地基 | 2 周 | 2 周 | G1-PIT 与三时间字段的 schema 设计 |
| P1 学术线贯通 | 3–4 周 | 4–5 周（抽取调用量为瓶颈） | PDF 解析失败率、OCR 占比 |
| P2 口径线 | 3 周 | 3–4 周 | 可修订数据的 vintage 落地难度 |
| P3 消歧与融合 | 2–3 周 | 3 周 | 消歧 gold set 的标注成本 |
| P4 迭代与版本 | 2 周 | 2 周 | 语义重编译的增量正确性 |
| P5 质量与交付 | 2 周 | 2–3 周 | 形式化集的命题选取 |

排期以**门禁达标**为准，不以周数为准；未达标则延期，不降低阈值。

**排序理由**：口径线（P2）早于深度学术抽取完成，因为三线合一的最小可用形态是"口径库 + 实体映射 + 少量学术证据"。若先做完深度学术抽取而没有口径层，仍会得到一个"知道很多但无法复算"的知识库——这是纯文献型 KG 的典型失败模式。

### 9.6 风险登记册

| 风险 | 影响 | 概率 | 对策 |
|------|------|------|------|
| 口径漂移（同名指标被静默取单一口径） | 高 | 中 | 口径独立建模 + 双签 + restated 标注 + 同名异义陷阱集 |
| LLM 幻觉污染知识库 | 高 | 中 | 越界断言硬门禁 ≤ 0.02 + 证据定位强制 + 抽样人工 + 形式化门禁 |
| 实体误并导致错误结论传导 | 中 | 中 | 阈值分流 + 陷阱集 + 可回滚 merge_log + 审计 |
| 本体膨胀导致不可维护 | 中 | 高 | 六问完备性 + 标签配额与复审 + 月度治理会 + 降级规则 |
| 合规与出网风险 | 高 | 低 | 敏感度分级 + 记录级模型路由 + 日志脱敏 + local-only 禁 egress |
| 本地算力与成本 | 中 | 中 | 本地模型优先 + 记录级路由 + 批量处理 + 提示词缓存 |
| 过度工程拖慢交付 | 中 | 中 | 分期交付，每期以门禁为准入；P0–P2 不做 UI |
| 复现失效（模型升级导致结果漂移） | 中 | 中 | 模型指纹 + 种子 + 提示词哈希入 manifest + 回归集锁定 |
| 只做学术线、口径线拖延 | 中 | 中 | 口径线与消歧提前到 P2/P3 |
| 双时间模型实现复杂度超预期 | 低 | 中 | 先以 valid_from/valid_to 起步，transaction_time 后置 |

### 9.7 七环节设计要点速查

| 需求环节 | 本方案的回答 | 核心机制 |
|---------|------------|---------|
| 整体知识库架构设计 | 五层架构 + 三线合一本体 + claim 为知识单元 + **外部对齐层（FIBO/FIRE）与本地扩展层双层类目** | §1 §2 §2.2 |
| 底层数据源管理 | 四级分层（S1 学术 / S2 教学 / S3 公开网络 / S4 专业源预留）+ **ODCS 数据契约 + 金融域扩展位** + canonical 六类记录 + 注册表（敏感度 / 发布权利）+ Point-in-Time 纪律 + **口径表达式 DSL 与求值语义** | §3 §3.8 §2.8 |
| 知识抽取打标 | 四层抽取（E1 解析→E4 断言合成）+ 受控词表约束 + 少样本注入与自检 + 十维标签体系 + 数值复现 | §4 |
| 知识消歧融合 | 实体/术语/口径三类消歧 + 四步流水线 + 阈值分流 + 四类冲突检测与消解 + 可回滚合并 + **证据综合层（claim family / null result / 族级证据等级）** | §5 §2.7 |
| 知识更新迭代 | 九类触发源 + 增量管线与影响分析 + 语义重编译策略（推断可重算、人工判断永不覆盖）+ 反馈闭环规则沉淀 | §6 |
| 版本管理 | 四条版本线 + 发布清单 manifest + 存储布局 + 变更审计 + 回滚与并行期 | §7 |
| 质量评估 | 七维 36 项指标（v1.2 增切片一致）+ 六层评测集（**逐切片**）+ 五层校验 + 三级形式化门禁 + 按 Q1/Q2/Q3 裁剪的覆盖度门禁 + 分层人工认证 + 七道运行时门禁 + **CI 开发期门禁** + **最差切片看板** | §8 |


### 9.8 Agent 消费契约（v1.2 新增，见 V1.1-10）

知识库建成后的主要消费者是投研 agent。契约必须固定"调用顺序"与"引用格式"，否则每次回答的可核验性都不一样。

**四件套工具**：

| 工具 | 输入 | 输出 | 约束 |
|------|------|------|------|
| `resolve_concept` | 自然语言术语（中 / 英 / 别名） | 概念 ID + 别名 + 适用域 | 必须返回唯一候选或明确列出候选，不允许静默择一 |
| `resolve_metric_spec` | 概念 ID + 可选口径偏好 | metric_spec ID + 生效期 + 基准算例 | 多个口径变体时必须全部返回，由调用方或用户指定 |
| `retrieve_evidence` | claim_id / family_id / 关键词 | claim + 证据 locator + 口径依赖 + 状态 | 按 §8.5 的查询类返回；命中 family 时返回族级汇总（§2.7） |
| `assemble_answer` | 结构化查询结果 | 带引用的回答 | 引用格式固定，见下 |

**强制调用顺序**：`resolve_concept` → （Q1 / Q2 时）`resolve_metric_spec` → **覆盖度检查**（§8.5，按查询类）→ `retrieve_evidence` → `assemble_answer`。
**覆盖度检查不可跳过**：跳过即视为非法调用，agent 侧应拒绝输出。

**引用格式（每次回答固定）**：

```
结论：<族级结论或单条 claim 陈述>          [claim_id | family_id]
口径：<metric_spec 名称与版本>              [metric_spec_id]
证据：<文献 / 发现 + 定位>                   [paper_id, p.1087 Thm.3]
时效：<valid_from ~ valid_to / as_of>       [known_at]
置信：<0-1 + 证据等级>                     [evidence_grade]
限制：<缺口、异质性、发表偏差、拒答理由>
```

**本体必须提供面向 LLM 的 verbalisation**：每个概念需一段自然语言描述（含中英别名、适用域、典型误用），供 agent 直接消费；纯 schema 字段不足以支撑推理。本体的导出格式与 Apache Ossie（incubating）对齐，见 §2.6。

---

## 附录 A. 关键术语对照表

| 中文术语 | 英文 / 本方案标识 | 对应开源概念 |
|---------|------------------|--------------|
| 知识单元（断言） | claim | Auto Ontology: Concept + Certification 的合并体 |
| 概念 / 术语 | concept | Auto Ontology: Concept |
| 指标口径 | metric_spec | Auto Ontology: Metric（SQL 属性）→ 金融域为公式 + 单位 + 频率 + 样本域 |
| 数据字段映射 | mapping / data_field | Auto Ontology: Mapping（列属性） |
| 实体关系 | relation | Auto Ontology: Relationship（join） |
| 血缘 / 溯源 | lineage / provenance | Auto Ontology: Lineage；W3C PROV-O |
| 认证 | certification | Auto Ontology: Certification |
| 覆盖度判定 | coverage / answerable | Auto Ontology: check_answerable |
| 语义编译 | semantic compilation | Auto Ontology: ingestion + compilation 两阶段 |
| 标签 | tag | SKOS concept / topic |
| 消歧 | disambiguation / entity resolution | semantica: conflicts + deduplication |
| 口径冲突 | caliber conflict | 本体系新增（金融域特有） |
| 同名异义 | polysemy | 本体系新增（金融域特有） |
| 双时间 | bi-temporal | semantica: BiTemporalFact |
| 时点正确 / 已知性 | point-in-time / known_at | RelBench v2 的 leakage-safe 时间切分 |
| 数据版本 | vintage | 宏观初值与修订值分离存储 |
| 假设族 | claim family / evidence synthesis | FActScore 原子事实 + ALCE 引用召回精度 |
| 零效应结果 | null_result | 本体系新增（与"未报告"严格区分） |
| 查询分类 | Q1 数据查询 / Q2 口径查询 / Q3 证据查询 | 本体系新增（Auto Ontology answerable 的按类裁剪） |
| 冲突对 | conflict_case | 本体系新增（claim 级） |
| 复算 / 数值复现 | numerical replication | %PAPER_ROOT% pilot_distill |
| 形式化门禁 | formal verification gate | %TEXTBOOK_ROOT% Lean4 管线 |
| 证据定位 | evidence locator | %PAPER_ROOT% locator 规范 |
| 敏感度分级 | sensitivity | %PAPER_ROOT% AGENTS.md |

---

## 附录 B. 参考来源

**本地资产**

- `%PAPER_ROOT%` — 论文库分类/重命名与知识库构建工程（`spec.md`、`paper_knowledge_base_plan.md`、`Paper_Organized_v2/`、`pilot_distill/`、`AGENTS.md`）
- `%TEXTBOOK_ROOT%` — 数学教材知识图谱工程（`schemas/math_kg_schema.yaml`、`scripts/gatekeeper.py`、`scripts/critic.py`、`scripts/validate_knowledge_graph.py`、`scripts/verification_ledger.py`、`kg_dashboard/`、`scripts/llm_client.py`）
- `%SEMANTICA_ROOT%` — 知识工程框架（`semantica/ingest`、`semantica/conflicts`、`semantica/deduplication`、`semantica/ontology`、`semantica/provenance`、`semantica/change_management`、`semantica/evals`、`ARCHITECTURE.md`）

**外部参考**

- NVIDIA Auto Ontology — <https://github.com/NVIDIA/auto-ontology> （六问本体模型、Generate→Certify→Answer、语义编译、check_answerable、Ossie 互操作）
- RelBench v2 — <https://github.com/snap-stanford/relbench> （leakage-safe 时间切分；v1.1 §3.8 PIT 纪律的工程范式）
- FActScore — <https://aiwiki.ai/wiki/factscore> （原子事实分解与判定；v1.1 §2.7 证据综合层的粒度依据）
- ALCE — <https://www.scholay.com/dataset/alce> （引用召回/精度；v1.1 §2.7 族级证据强度指标参考）
- 独立评审报告 — %F2K_ROOT%\设计评审报告_盲区扫描与外部锚点.md （v1.1 的变更依据与剩余盲区清单）
- Apache Ossie — 语义模型交换标准
- W3C PROV-O — 溯源与审计标准
- SKOS — 概念体系与同义关系
- LinkML / SHACL / JSON Schema — 本体与约束校验
- Lean4 — 形式化验证门禁
- LightRAG / nano-graphrag / Microsoft GraphRAG / LlamaIndex — 图检索增强方案对比
- Marker / PaddleOCR / MinerU / PyMuPDF / GROBID — 文档解析工具链

---

> 本文档为设计交付物，不含可运行实现。所有涉及"已具备"能力的描述均指三个本地仓库中已存在的资产；所有涉及"预留"的能力均指仅定义契约、本期不实跑。

---

## 10. 修订记录

### 10.1 v1.0 → v1.1（2026-12-23）

依据：独立评审报告《设计评审报告_盲区扫描与外部锚点》§5 修订清单 **V1.1-01～V1.1-04**。评审报告其余条目（V1.1-05～21）尚未纳入本版。

| 编号 | 变更 | 落点章节 | 状态 |
|------|------|---------|------|
| V1.1-01 | 新增 Point-in-Time 纪律章：三时间语义（business_valid / known_at / transaction_time）、as_of 绑定强制、vintage 并存、公告日与生效日分离、派生结论继承可知性约束、PIT 自检 | 新增 §3.8；§6.4 增补三时间说明；§2.4 契约引入 as_of_semantics 字段 | 已落实 |
| V1.1-02 | 新增门禁 G1-PIT：事实类查询未声明 as_of → 拒绝执行；缺 vintage → FIX 回炉；隐式取最新值 → REJECT 隔离；发布门禁纳入 PIT 抽检 | §8.7 门禁表（由六道增至七道）、§8.9 第 2 项、§8.1 新增时点正确指标、§9.5 P0 退出标准 | 已落实 |
| V1.1-03 | 新增证据综合层：claim family 归族、effect 结构化、null_result 一等公民、族级证据等级 A/B/C/D、异质性与发表偏差提示；claim 契约扩展字段；新增质量指标三项 | 新增 §2.7；§2.4 契约扩展；§8.1 指标；§5.3 族内异质性区分与管线顺序提示；§9.5 P1/P3 退出标准；§9.7 速查表 | 已落实 |
| V1.1-04 | 覆盖度门禁改为按查询三分类（Q1 数据查询 / Q2 口径查询 / Q3 证据结论查询）裁剪；检查集增加时点覆盖与族级覆盖；§1.3 三线合一判定规则同步修订并解除对 Q1 的文献证据要求 | §1.3 判定规则、§8.5 全节重写、§8.1 指标、§9.7 速查表 | 已落实 |

**未纳入 v1.1 的评审条目**：V1.1-05～21。**已在本版（v1.2）全部落实**，逐条落点见 §10.3。

### 10.2 变更影响说明（v1.0 → v1.1 段）

- **不破坏既有设计**：本次仅新增与修正判定规则，未删除任何类目、关系或门禁；§2.3 的关系类型体系、§7.2 的四条版本线、§9.3 的技术选型均未变。
- **新增字段的兼容策略**：`known_at`、`claim_family_id`、`null_result`、`effect` 四项均为**可选缺省**（缺省视为"未记录"），存量数据不需回填；但**新建内容必须填写**，由 §8.1 的"as_of 绑定合规率""族级证据等级可计算率""null_result 标注率"在发布门禁上逐步收紧。
- **门禁数量变化**：流水线门禁由六道增至七道（新增 G1-PIT），§8.7、§8.9、§9.5、§9.7 的表述已同步。
- **规则变更的追溯**：§1.3 判定规则由"一刀切要求文献证据"改为"按查询类裁剪"，属**语义规则变更**，按 §2.6 的本体 SemVer 规则应记为 minor；本次以文档版本 v1.0 → v1.1（patch）发布，因其变更的是设计文档本身而非知识库本体，两套版本线相互独立。

### 10.3 v1.1 → v1.2（2026-12-23）

依据：独立评审报告 §5 修订清单 **V1.1-05～V1.1-21**（全部剩余条目）。本版同时修复了 v1.1 §5.3 的段落重复缺陷。

| 编号 | 变更 | 落点章节 | 状态 |
|------|------|---------|------|
| V1.1-05 | 类目与关系改为"外部对齐层（FIBO / FIRE）+ 本地扩展层"双层结构，附类目映射表、关系映射表与纪律三条 | §2.2 对齐层与两张映射表；§2.3 关系外部对齐表 | 已落实 |
| V1.1-06 | Connector 协议改为 **ODCS 为准 + 金融域扩展位**（x-finance.*），registry 字段与 ODCS 一一映射 | §3.2 契约分层、ODCS 契约样例、运行时契约四条、字段映射 | 已落实 |
| V1.1-07 | §5 重构为 **归并（§5.3）→ 族归集（§5.4）→ 冲突检测与消解（§5.5）→ 融合（§5.6）**，新增 claim 级归并规则五条 | §5.3–§5.6 全节；§2.7 与 §9.1 交叉引用同步 | 已落实 |
| V1.1-08 | 新增 corporate_action / constituent_change 实体；asset 属性由单值改为区间有效；announced_at 与 effective_at 强制分离 | §2.2 市场实体线两行 + 区间有效说明 | 已落实 |
| V1.1-09 | 口径表达式 DSL + 求值语义八条 + 基准算例 | 新增 §2.8 | 已落实 |
| V1.1-10 | Agent 消费契约：四件套工具、强制调用顺序、固定引用格式、面向 LLM 的本体 verbalisation | 新增 §9.8 | 已落实 |
| V1.1-11 | 对抗与威胁模型：信任分级 T0/T1/T2、片段级脱敏、抽取产物禁入指令通道、派生知识继承最严发布约束 | 新增 §6.7 | 已落实 |
| V1.1-12 | 质量指标按语料切片分层；gold set 逐切片维护；发布逐切片比对（均值下降但切片均达标同样阻断） | §8.1 切片一致两指标与切片维度说明；§8.2 切片表、逐切片比对规则、外部基准引用表；§8.9 第 3 项 | 已落实 |
| V1.1-13 | 看板增加"最差切片"视图并置顶 | §8.8 | 已落实 |
| V1.1-14 | 目录布局补 tests/；新增 **CI 开发期门禁**（schema 校验 / 规则回放 / 口径基准算例 / 门禁自检 / 契约校验） | §7.2 布局；新增 §8.7.1 | 已落实 |
| V1.1-15 | source registry 增加 publish_rights；区分内部发布与对外发布；派生知识继承源的最严约束 | §3.1 registry 字段；§3.4 发布权利表与两条纪律 | 已落实 |
| V1.1-16 | 反馈闭环增加"从消歧复核与仲裁反哺别名/消歧词表"的四步回路 | §6.5 词表反哺回路 | 已落实 |
| V1.1-17 | 消费者契约：API 版本与本体版本解耦、弃用政策、破坏性变更判定、可复现承诺、可见性 | §7.2 消费者契约表 | 已落实 |
| V1.1-18 | 分级模型路由表 + 每阶段调用量与墙钟估算；排期按调用量修正为"以门禁达标为准" | §9.3 路由与成本模型表；§9.5 排期修正表 | 已落实 |
| V1.1-19 | paper_cli 标注为**可运行实现**（非仅规范）；semantica 的 competency_questions.py 与 ontology_evaluator.py 标注为六问完备性可复用底座 | §9.1 v1.2 复用修正 | 已落实 |
| V1.1-20 | 阈值与工具版本号加"设计建议值 / 待复核"标注；补外部基准引用 | §3.1 限流参数提示；§4.2 工具版本提示；§8.1 阈值性质提示；§8.2 外部基准引用表 | 已落实 |
| V1.1-21 | Apache Ossie 补 incubating 状态与 Auto Ontology 转换器细节 | §2.6 导出目标矩阵；§9.8 | 已落实 |

**v1.2 的连带修订**：§5 章节重构（V1.1-07）导致 §2.7 与 §9.1 的交叉引用同步更新；§9.7 速查表按本版能力重写；§10.1 的"未纳入"条目清零。

### 10.4 版本链留存状态

| 版本 | 文件 | 留存方式 |
|------|------|---------|
| v1.0 | `金融投研知识工程体系_架构设计方案_v1.0.md` | 发布时直接复制（原件） |
| v1.1 | `金融投研知识工程体系_架构设计方案_v1.1.md` | **由 v1.0 原件 + §10.1 变更清单重建**——v1.2 变更与 v1.1 在同一文件上连续应用，v1.2 落盘时该文件已含 v1.2 内容，无法直接复制出 v1.1 原件。重建结果与当时会话记录相差 3 字节 / 1 行（§10 修订记录措辞），语义一致 |
| v1.2 | `金融投研知识工程体系_架构设计方案.md` | 仓根历史制品（**已冻结**，本版即由此件改造而来） |
| v1.3 | `spec/finance2kg-knowledge-engineering/DESIGN.md` | 此前版本（制品管线版：DC1 front-matter + §9.8 归位 + §10.6 合规说明；**技术结论未变**）——未单独留存副本：v1.4 与之同文件，差异仅头部「基于调研」引用行 |
| v1.4 | `spec/finance2kg-knowledge-engineering/DESIGN.md` | 此前版本（引用同步版：「基于调研」行同步为 RESEARCH v1.1；**本版不新增设计内容**）——未单独留存副本：v1.5 与之同文件，差异仅头部引用行与版本链 |
| v1.5 | `spec/finance2kg-knowledge-engineering/DESIGN.md` | 此前版本（**引用同步版 2**：头部「基于调研」行同步为 RESEARCH v1.2；**本版不新增设计内容**）——未单独留存副本：v1.6 与之同文件，差异为 §2.2/§2.3 映射落地、头部行与 §10.7 |
| v1.6 | `spec/finance2kg-knowledge-engineering/DESIGN.md` | 此前版本（**P-012 对齐映射表落地**：FIBO 域级映射 25 类目 + FIRE 类型级映射 13 实体/18 关系 + 机械核验协议；§2.3 关系对齐初稿按域级锚点修正）——未单独留存副本：v1.7 与之同文件，差异为 §2.8 基准向量集、头部行与 §10.8 |
| v1.7 | `spec/finance2kg-knowledge-engineering/DESIGN.md` | 此前版本（**P-013 基准向量集落地**：§2.8 GV-01~GV-12 自包含回归集 + 机械核验协议 + 三处求值语义裁决）——未单独留存副本：v1.8 与之同文件，差异仅头部引用行与 §10.4 |
| v1.8 | `spec/finance2kg-knowledge-engineering/DESIGN.md` | 此前版本（**引用同步版 3**：「基于调研」行同步为 RESEARCH v1.4；本版不新增设计内容）——未单独留存副本：v1.9 与之同文件，差异为 §3.9、§8.7.1、头部行与 §10.9 |
| v1.9 | `spec/finance2kg-knowledge-engineering/DESIGN.md` | 此前版本（**P-026 / P-027 总纲回写轮**：新增 §3.9 三轴设计节 + §8.7.1 CI 门禁表增 M10 / M11）——未单独留存副本：v1.10 与之同文件，差异为头部「基于调研」引用行与版本链（引用同步版 4） |
| v1.10 | `spec/finance2kg-knowledge-engineering/DESIGN.md` | 此前版本（**引用同步版 4**：「基于调研」→ RESEARCH v1.5）——未单独留存副本：v1.11 与之同文件，差异为头部引用行与版本链（引用同步版 5） |
| v1.11 | `spec/finance2kg-knowledge-engineering/DESIGN.md` | 此前版本（**引用同步版 5**：「基于调研」→ RESEARCH v1.6）——未单独留存副本：v1.12 与之同文件，差异为头部引用行与版本链（引用同步版 6） |
| v1.12 | `spec/finance2kg-knowledge-engineering/DESIGN.md` | 此前版本（**引用同步版 6**：「基于调研」→ RESEARCH v1.7）——未单独留存副本：v1.13 与之同文件，差异为头部引用行与版本链（引用同步版 7） |
| v1.13 | `spec/finance2kg-knowledge-engineering/DESIGN.md` | 此前版本（**引用同步版 7**：「基于调研」→ RESEARCH v1.8）——未单独留存副本：v1.14 与之同文件，差异为头部引用行与版本链（引用同步版 8） |
| v1.14 | `spec/finance2kg-knowledge-engineering/DESIGN.md` | 此前版本（**引用同步版 8**：「基于调研」→ RESEARCH v1.9）——未单独留存副本：v1.15 与之同文件，差异为头部引用行与版本链（引用同步版 9） |
| v1.15 | `spec/finance2kg-knowledge-engineering/DESIGN.md` | 此前版本（**引用同步版 9**：「基于调研」→ RESEARCH v1.10）——未单独留存副本：v1.16 与之同文件，差异为头部引用行与版本链（引用同步版 10） |
| v1.16 | `spec/finance2kg-knowledge-engineering/DESIGN.md` | 此前版本（**引用同步版 10**：「基于调研」→ RESEARCH v1.11）——未单独留存副本：v1.17 与之同文件，差异为头部引用行与版本链（引用同步版 11） |
| v1.17 | `spec/finance2kg-knowledge-engineering/DESIGN.md` | 此前版本（**引用同步版 11**：「基于调研」→ RESEARCH v1.12）——未单独留存副本：v1.18 与之同文件，差异为头部引用行与版本链（引用同步版 12） |
| v1.18 | `spec/finance2kg-knowledge-engineering/DESIGN.md` | 此前版本（**引用同步版 12**：「基于调研」→ RESEARCH v1.13）——未单独留存副本：v1.19 与之同文件，差异为头部引用行与版本链（引用同步版 13） |
| v1.9 | `spec/finance2kg-knowledge-engineering/DESIGN.md` | 当前文件（**P-026 / P-027 总纲回写**：新增 §3.9 三轴设计节 + §8.7.1 CI 门禁表增 M10 / M11 两行） |

**v1.1 → v1.2 附带修复**：v1.1 §5.3 中"与族层异质性的区分"与"管线顺序"两段因编辑操作被重复写入两次（当时未被检出），v1.2 已去重并随章节重构同步为 §5.5。该缺陷说明**发布前的自动核验必须包含重复段落检测**，已纳入本版核验套件。

### 10.5 v1.2 变更影响说明

- **语义变更（需按本体 SemVer 记 minor）**：§2.2 类目体系由单层改为双层（外部对齐层 + 本地扩展层）、§5 章节编号重排、§3.2 Connector 契约由自研改为 ODCS、§8.5 覆盖度检查集扩展为切片化。
- **新增实体与接口**：corporate_action、constituent_change 两类实体；口径表达式 DSL 与求值语义八条；§9.8 的四个 agent 工具为接口约定而非图谱实体。
- **对既有数据的影响**：`known_at`、`publish_rights`、`claim_family_id`、`null_result`、`effect`、`x-finance.*` 六项均为可选缺省，存量数据不需回填；新建内容必须填写，由 §8.1 对应指标在发布门禁上逐步收紧。
- **对既有接口的影响**：§3.2 的 Connector 契约字段名改为 ODCS 标准字段 + x-finance.* 扩展位；已按 ODCS 映射实现，无二次映射。
- **对既有流程的影响**：§5 重构后，管线顺序由"抽取→冲突检测"改为"抽取→归并→族归集→冲突检测→消解"，涉及 §9.5 P3 的产出与退出标准，已同步。

```

### 10.6 合规改造说明（v1.2 → v1.3，制品管线版）

本节登记本文件进入 `%SPEC_WORKFLOW_ROOT%` 治理体系所做的**结构性改造**——与 §10.1 / §10.3 的**内容性修订**分属两条线；本节不改任何技术结论。

| 改造项 | 动作 | 依据 |
|--------|------|------|
| DC1 七字段 front-matter | 头部由「版本 / 发布日期 / 状态」散文块改为 `id / type / version / status / date / depends / upstream` 七字段围栏 | 上游 PLAN §1 DC1 |
| 头部声明行 | 增「基于调研」行，指向 RESEARCH v1.0 | DC5 |
| 文档命名 | 沿用上游模板与上游 feature 目录的实际形态 `DESIGN.md`；全局唯一性由 front-matter `id` 承载 | DC1 命名规则（偏离登记见 COMPLIANCE_TABLE C-1） |
| 章节顺序 | §9.8 由「附录 B 之后」移至 §9.7 之后 | §N 顺序连续性 |
| 断言登记 | 本文件不再重复登记 A/B/C；逐条断言的证据强度统一登记在 RESEARCH §0 与附录 B/C | F2K-ASSERTION §1 |
| 命名空间 | 稳定 ID 登记在 SPEC_PROCESS.md §5；本文件的 `D1–D11` 与 `V1.1-*` 分别属设计决策与实例级修订编号 | DC4 |

**已知结构偏差（诚实登记，不掩盖）**：

1. §9.2 与附录 B 的外部锚点**未逐条标注 T1–T4 分层与取证等级**——本轮改造只把分层与取证登记集中到 RESEARCH，避免同一事实两处登记的割集；代价是 DESIGN 内部不能自证其锚点强度。查证路径见 [RESEARCH](./RESEARCH.md) 附录 C。
2. §8.1 阈值仍为「待复核」标注状态（gold set 校准挂 P-014，假设区 H-07）；§3.1 限流参数与 §4.2 工具版本号已于 P-011 取证轮取得 A 级锚点（A-33 / A-32），其「待复核」标注随 §8.1 校准统一处理。
3. 本件的断言等级为 **A/B/C 三轴**：A 类事实类与 B 类推断类的逐条登记在 RESEARCH，本件不再建第二份登记。

### 10.7 v1.5 → v1.6（2026-12-25，P-012 对齐映射表落地）

依据：[PROGRESS](../../docs/PROGRESS.md) **P-012**（验收标准：映射表可机械核验）+ 外部锚点 **A-35 / A-36 / A-37**（RESEARCH v1.3 取证轮新增）。v1.2（V1.1-05）落地的映射初稿为**方向级**（未枚举、不可机械核验），本版按官方源全量枚举并补机械核验协议。

| 编号 | 变更 | 落点章节 | 状态 |
|------|------|---------|------|
| P012-01 | FIBO 映射由 7 行初稿改为 **25 类目全量枚举**（M-01~M-25，逐类恰一行；状态词表封闭三值）；修正初稿两处——sector 无行业分类域（IND 为指数与指标域）、computed_from/sourced_from 的「数据溯源关系族」未在域级证实 | §2.2 FIBO 域级映射表 | 已落实 |
| P012-02 | FIRE 对齐由散文改为 **类型级全量映射**（E-01~E-13 实体 + X-01~X-18 关系；类型拼写依官方仓 `fire_types.json`，A-36） | §2.2 FIRE 类型级映射两张表 | 已落实 |
| P012-03 | 新增**机械核验协议**（Python，E1 可重放，四检查：类目双射 / 域码与状态词封闭 / E·X 行数与唯一性 / 状态计数）——2026-12-25 实测 4/4 PASS | §2.2 协议块 + 判读规则 | 已落实 |
| P012-04 | §2.3 关系外部对齐初稿按域级锚点修正（instance_of → FND；computed_from/sourced_from 改判无对应） | §2.3 对齐表 | 已落实 |
| P012-05 | 已知结构偏差第 2 项按 P-011 取证结果更新（限流/版本号锚点已取得） | §10.6 偏差清单 | 已落实 |

**变更影响**：不新增/删除任何类目、关系或门禁——本版只把既有类目体系与外部标准的对齐**落成可机械核验的登记面**；本体 SemVer 不触发（无 domain/range 变更）。F2K-DIS-002 随本版转 resolved（PROGRESS P-012 结案）。

### 10.8 v1.6 → v1.7（2026-12-25，P-013 基准向量集落地）

依据：[PROGRESS](../../docs/PROGRESS.md) **P-013**（验收标准：每个口径附输入 + 期望输出）+ [F2K-DIS-003](../../docs/discoveries/README.md)（「可复算」目前只有语义没有回归向量）。§2.8（V1.1-09）落地的基准算例为格式示意（fixture 占位引用，不可重算），本版把回归向量落成自包含、可机械重算的登记面。

| 编号 | 变更 | 落点章节 | 状态 |
|------|------|---------|------|
| P013-01 | 新增**基准向量集 GV-01~GV-12**（每向量自包含输入——显式序列或确定性生成协议——+ 实算期望值；断言面 = 长度 / null 计数 / 末端值，小向量另附逐点序列；覆盖 DSL 五元素 × 求值语义 S1/S2/S3/S4/S6/S7/S8，S5 由 G2 门禁承载并注记） | §2.8 golden-vectors 机读块 | 已落实 |
| P013-02 | 新增**机械核验协议**（Python 3.10+ 纯标准库，E1 可重放；12 向量三断言面比对）——2026-12-25 实测 12/12 PASS | §2.8 协议块 + 判读规则 | 已落实 |
| P013-03 | 求值语义**三处补全性裁决**：`std` 自由度钉住 ddof=1（未声明不得求值）；`winsorize` 分位阈值随口径版本显式发布（PIT 合规，不得求值时用全样本分位数）；方差为 0 时 `std` 输出 null（语义 2 字面化） | §2.8 裁决段 | 已落实 |
| P013-04 | 既有 `baseline_example` 标注为**格式示意**（fixture 占位不作回归判据）；正式回归向量以 GV 集为准 | §2.8 说明段 | 已落实 |
| P013-05 | §8.7.1 门禁行「口径基准算例」改指基准向量集（GV-01~GV-12） | §8.7.1 门禁表 | 已落实 |

**变更影响**：不新增/删除任何口径、字段或门禁——本版只把「可复算」从求值语义落成回归向量登记面；三处裁决为**语义补全**（钉住歧义，不改变已声明的语义八条），本体 SemVer 不触发（无 domain/range 变更）。F2K-DIS-003 随本版转 resolved（PROGRESS P-013 结案）。

### 10.9 v1.8 → v1.9（2026-12-25，P-026 / P-027 总纲回写）

依据：用户指令（2026-12-25）——**落地成果须回写补充进本总纲体系**。P-026 / P-027 的登记面已落（M7 样本 26：适配层 v1.3 + RESEARCH §2.5 + M7 §6 / §7 + 判定表 C-7 / C-8），本版把三轴的设计定位与门禁载入 DESIGN 总纲正文。

| 编号 | 变更 | 落点章节 | 状态 |
|------|------|---------|------|
| RW-01 | 新增 **§3.9 三轴设计节**（**索引式**：定位 + 指针表 + 生效范围与实施位相，细节链接至适配层 / RESEARCH / M7——总纲写法规范 DEC-028） | §3.9 | 已落实 |
| RW-02 | **§8.7.1 CI 门禁表增 M10 / M11 两行**（断言交叉验证门禁 / 材料处理门禁；对 2026-12-25 后新增断言生效，存量不追溯） | §8.7.1 | 已落实 |
| RW-03 | 头部版本行 / 版本链 / §10.4 vtable 级联 | 头部与 §10.4 | 已落实 |

**变更影响**：不新增/删除任何类目或口径——三轴为**证据与来源治理面**的设计承载；登记面真值源仍在适配层 / RESEARCH §2.5 / M7 §6–§7（本版为总纲层定义与指针，不双写逐条数据）；门禁 M10 / M11 的机械触发执行属 P-014 实现期。本体 SemVer 不触发。
