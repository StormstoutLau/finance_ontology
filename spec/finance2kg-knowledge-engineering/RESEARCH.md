# 调研文档：金融投研领域知识工程体系

---

id: finance2kg-knowledge-engineering-RESEARCH
type: design
version: 1.14
status: verified
date: 2026-12-25
depends: []
upstream: null
---

> **Feature**：finance2kg-knowledge-engineering（金融投研领域知识工程体系）
> **创建日期**：2026-12-23
> **状态**：verified（调研与评审流程已完成；**逐条断言的证据强度另见 §0 与附录 B/C**，文档状态不等价于每条断言均已取证）
> **Spec 步骤**：Step 1–2（调研 → 调研 Review）
> **被取代**：`设计评审报告_盲区扫描与外部锚点.md`（本仓根目录，保留为历史制品；本文件是其断言分级化的后继）
> **命名空间消歧**：本文件用 `DA-*` 表示评审得到的**决策锚点**、用 `BS-*` 表示**盲区**、用 `V1.1-*` 表示**修订项**；设计文档 [DESIGN.md](./DESIGN.md) §0.2 的 `D1–D11` 是**关键设计决策**，与之不重号。

---

## 0. 断言统计表

> **统计唯一声明处（R7：声明 = 机械重数）**。由 `python scripts\dc_validator.py` 的 M4 规则对账：按 `【A】` 行内标记重数 A 类、按附录 B 的 `"id": "B#"` 重数 B 类、按附录 C 的 `[H#]` 重数假设区条目。**禁止手改本表**。

| 类别 | 计数 | 含义 |
|------|------|------|
| A 事实类 | 62 | 单点外部可验证，须 URL + 可 grep 原文引文 |
| B 推断类 | 10 | 综合多源推理得出，须显式推理链 + 依赖源各自 A 级证据 |
| 假设区 | 2 | 无足够证据，禁止进入正文结论 |

> **C 类判断**不计入上表（承上游 DR-2：C 类标记格式无统一契约，首版不对账），登记于 §3.4。

**取证等级分布说明**：A 类 62 条中，外部一手权威（T1）56 条、外部二手权威（T2）1 条、本机可复算事实（E1）5 条。两轮取证纪律一以贯之：首建轮把外部锚点由"摘要级可见"升级为"原文级可 grep"，并把未达标的条目**主动降级**进假设区而不留在正文当结论；**P-011 取证轮（2026-12-24）**把 11 条假设按一手原文升级为 A 级（产出 A-22 ~ A-35 共 14 条；其中原 H-5 / H-6 / H-15 的表述经原文证伪后**按实值改写登记而非照抄假设**），假设区收缩至 5 条，全部引文另经 curl + `grep -F` 机械逐字复验（见 §2.1 取证轮注记）；**P-012 取证轮（2026-12-25）**增 A-36 / A-37（FIRE 官方类型枚举 + FIBO 域名行），为 DESIGN v1.6 对齐映射表提供锚点；**P-032 调研轮（2026-12-25）**增 A-38 ~ A-43（威胁模型专项：提示注入攻防族 SecAlign / StruQ / WebInject / WARD 四篇 + OWASP GenAI LLM Top 10 (2025) LLM01 / LLM02 标准页），为 DESIGN §6.7 对抗与威胁模型提供外部锚点（F2K-DIS-021 结案）；NIST AI 600-1 官方介绍页 JS 渲染不可直取，按先例登记为未直取项、不引；**P-033 调研轮（2026-12-25）**增 A-44 / A-45（口径建模外部契约专项：dbt MetricFlow 官方 README + dbt Semantic Layer 指标契约属性参考，为 DA-3 口径独立建模提供外部对标——支撑强度由「弱」升「中」，F2K-DIS-022 结案）；BQL（Bloomberg Query Language）官方载体不可公开直取（主站 bot-wall 超时 / ems 子域超时 / 无公开仓库 / arXiv 无用例论文 / archive.org 不可达），登记为未直取项、不引；**P-034 合并调研轮（2026-12-25）**增 A-46 ~ A-49（BS-13 / BS-14 / BS-16 三面合并取证：GitHub Actions CI 官方文档 + Creative Commons BY-SA 4.0 ShareAlike 条款 + SemVer 2.0.0 规范 + Kubernetes 弃用政策——CI 门禁、publish_rights 派生继承约束、API 版本解耦与破坏性变更控制三个设计落点的外部对标补全，F2K-DIS-023 结案）；**P-035 调研轮（2026-12-26）**增 A-50 ~ A-52（D9 Point-in-Time 专项：PIT / TTC 评级哲学正式化（Kalkbrener & Packham）+ WFA purge gaps 信息泄漏协议 + 回测不可决情形处理——为 DESIGN §3.8 / G1-PIT 提供外部对标，DA-9 支撑强度升「中」，F2K-DIS-024 结案）；金融数据基础设施 PIT 方法论官方载体（Moody's / CRSP / IMF 工作论文页）不可公开直取（IMF 页重定向壳 / 评级机构 bot-wall / CRSP 登录墙），按先例登记为未直取项、不引。**P-036 调研轮（2026-12-26）**增 A-53 ~ A-55（D10 证据综合层专项：PRISMA 2020 报告规范 + Cochrane 手册 13 章非发表偏倚 + 15 章 GRADE 确信度分级——为 DESIGN §2.7 claim family / null result / 族级证据等级提供外部对标，DA-10 支撑强度升「中」，F2K-DIS-025 结案）；PROSPERO 国际预注册平台（约克大学 CRD）官方载体为 React SPA 壳（1350 字节骨架页，与 IMF 重定向壳先例同型）、GRADE 工作组官网连接失败——按先例登记为未直取项、不引。**P-037 调研轮（2026-12-27）**增 A-56 ~ A-61（假设区清剿 + DA-11 自证：Bird-Interact / BEAVER 论文成绩原文 + ODCS 契约字段级示例 + OpenMetadata 实体面 + KQA Pro 查询类型学与 qualifier knowledge + W3C SKOS——H2 / H13 / H14 升级闭合退出假设区，H3 维持待查证（arXiv 精确短语 0 命中、Semantic Scholar API 持续限流），DA-11 支撑强度升「中」；GICS / ISO 3166 / ISO 639 标准存在但官方载体不可静态直取，按 NIST 先例登记为未直取项、不引。**P-037 续轮（2026-12-27，用户指令「H3 / H7 调研」）**增 A-62（FActScore 论文实测值域——PerplexityAI 直接复制正确维基页面亦仅 71.5%，开放生成类事实性指标的 SOTA 级实测上限——H7 的外部实测值域对照：本仓 §8.1 结构化抽取门禁与生成类指标不同任务面不可直接对照）；H3 转「不可判定」（四通道零命中 + 历史评审报告自证转述失真，疑为 KGEval 误记）；H7 维持待查证（rationale 增强，gold set 校准仍挂 P-014 实施期）。**P-037 待办登记轮（2026-12-27）**：假设区四条（H2 / H3 / H13 / H14）查证与 DA-11 自证并入专项待办（用户裁决，源自总纲调研覆盖分析轮的显式留白清单）；H7 维持挂 P-014 实施期。假设区现状不变，查证执行后逐条升级 A 级或按状态三态词表转态。

---

## 1. 调研目标与方法

### 1.1 核心问题

1. 这套"金融投研知识工程体系"的设计骨架是否站得住——哪些部分有强外部锚点，哪些是自研且必须自证？
2. 有哪些**必须处理**的盲区（按严重度排序），每项对应什么修正？
3. 哪些地方**不该自己发明**，而应采用现成标准或现成实现？

### 1.2 方法与工具

| 工具 | 用途 | 说明 |
|------|------|------|
| `web_search` | 外部锚点取证 | 本轮取回页面正文并**摘录可 grep 原文**；未逐页打开的条目一律降级 |
| `web_fetch` | 直接抓取权威页 | 本机对部分站点抓取失败（见 §1.3） |
| 本机目录枚举 / 文件元数据 | 本地资产核验 | E1 级，可原样重放 |
| 对抗性自审 | 逐章找反例 | E4 级，按"发现 N 项"语气报告 |
| paper-search MCP（arXiv / Semantic Scholar API） | 学术原文定位 | **P-011 取证轮新增**：arXiv 题录与摘要检索 |
| `web_fetch`（donsetch，tier 1）+ curl 静态抓取 | 一手页面直取 | **P-011 取证轮新增**：arXiv abs / ar5iv / arxiv.org/html、GitHub REST API、PyPI JSON API、官方文档页 |
| curl + `grep -F` 机械复验 | 引文逐字复核 | **P-011 取证轮新增**：E1 级可重放探针，对渲染后正文逐字比对（HTML 实体与行内标签按解码后文本） |

### 1.3 取证边界（诚实声明，先声明再下结论）

1. **首建轮通道限制**：本机 `web_fetch` 对 `github.com` 与 `raw.githubusercontent.com` 抓取失败，外部原文经 `web_search` 返回的页面正文取得——该轮引文可 grep，但通道非逐页直取。**P-011 取证轮（2026-12-24）改为一手直取**：arXiv（abs / ar5iv / arxiv.org/html）经 `web_fetch`（tier 1）与 curl 静态抓取；GitHub 经 REST API（`api.github.com`：README raw+json、releases、repo 元数据）；PyPI 经 JSON API；官方文档页 curl 直取。`huggingface.co` 本机 TLS 阻断 ⇒ BGE-M3 模型卡经 BAAI 官方分发渠道 ModelScope 取同源文本（A-34）。全部新引文另经 curl + `grep -F` 机械逐字复验（HTML 实体与行内标签按解码后正文比对）。**P-012 取证轮（2026-12-25）同通道**：FIRE 类型清单经官方仓 `fire/data/fire_types.json`（GitHub API raw）+ 论文 PDF（donsetch tier 1 提取，双列表格有交错噪声——类型枚举以官方仓机读文件为准）；FIBO 域名行经 README raw+json。
2. 上一版评审报告的"✔/◐/✘"三档**不是断言强度分级**，与 A/B/C 不同轴；本文件**不沿用该标记**，改用 A/B/C + T1–T4 + E1–E5 三轴。
3. 凡涉及具体数字（实体数、样本量、版本号、榜单名次）而未取得原文引文者，**一律进附录 C 假设区**，不作为论据。
4. 本机仓库 `%SEMANTICA_ROOT%` **不含** FIBO 内容（E1 实测，见 A-21）；检索到的 FIBO 快照来自另一仓库，**不予采信**为本机资产。

---

## 2. 断言清单（A 类：事实类）

> 每条含：编号、等级标记、断言陈述、来源、**原文引文（可 grep）**、来源分层、取证等级。
> 等级标记列的单元格内容必须恰为 `【A】`——这是 `dc_validator` M4 的重数依据，**不得增删**。

### 2.1 外部一手权威（T1）

| 编号 | 等级 | 断言 | 来源 | 原文引文 | 分层 | 取证 |
|------|------|------|------|---------|------|------|
| A-01 | 【A】 | NVIDIA Auto Ontology 的本体回答**六个问题**，每个问题对应一个元素 | https://github.com/NVIDIA/auto-ontology | The ontology answers six questions, each with its own element: Question Element In Auto Ontology What does it mean? | T1 | E2 |
| A-02 | 【A】 | Auto Ontology 走**两阶段**：先生成供人认证的本体，再由 agent 从中回答问题 | https://redirect.github.com/NVIDIA/auto-ontology | Auto Ontology works in two stages: it generates an ontology that people certify, and the agent answers questions from it. | T1 | E2 |
| A-03 | 【A】 | 其认证环节可用 `check_answerable` / `ask_question` **经 MCP** 做可答性检查 | https://github.com/NVIDIA/auto-ontology | Certify: test the draft with real questions in Chat, or with check_answerable and ask_question over MCP. | T1 | E2 |
| A-04 | 【A】 | **ODCS v3.2.0**（Bitol · LF AI & Data，Apache-2.0）是数据契约的开放标准，定义为生产者与消费者之间机器可读、可版本控制的约定 | https://bitol.io/odcs | Open Data Contract Standard (ODCS) v3.2.0Apache 2.0Bitol · LF AI & Data ODCS is an open standard for data contracts: a machine-readable, version-controlled agreement between a data producer and its consumers. | T1 | E2 |
| A-05 | 【A】 | ODCS 契约是 **YAML 文件**，可像代码一样评审、比对与版本化 | https://bitol.io/odcs | A contract is a YAML file, so it is reviewed, diffed and versioned like code rather than buried in a wiki. | T1 | E2 |
| A-06 | 【A】 | ODCS 契约同时捕获**数据是什么、应当如何表现、承诺的服务级别** | https://bitol.io/odcs | It captures what the data is, how it should behave, and the service levels it promises — in YAML that is both human-readable and machine-executable. | T1 | E2 |
| A-07 | 【A】 | **Reconciliation** 是把数据集与外部源做匹配的过程 | https://openrefine.org/docs/manual/reconciling | Reconciliation is the process of matching your dataset with that of an external source. | T1 | E2 |
| A-08 | 【A】 | Reconciliation 整体过程包含**实体解析、字段（属性）匹配、重复记录检测**等子任务 | https://openrefine.org/docs/manual/reconciling | it is an overall process that often involves other tasks such as entity resolution, data field matching (property matching) and duplicate record detection. | T1 | E2 |
| A-09 | 【A】 | **FIRE** 数据集含 3,025 个实例，涵盖 **13 类命名实体类型与 18 类关系类型** | https://aclanthology.org/2024.findings-naacl.230 | Comprising 3,025 instances, the dataset encapsulates 13 named entity types along with 18 relation types. | T1 | E2 |
| A-10 | 【A】 | RelBench 提供 **66 个预测任务，采用固定时间切分（fixed temporal splits）** | https://github.com/snap-stanford/relbench | 66 predictive tasks with fixed temporal splits | T1 | E2 |
| A-11 | 【A】 | RelBench 原始基准为 NeurIPS 2024，**v2 扩展于 ICLR 2026 DATA-FM Workshop** | https://github.com/snap-stanford/relbench | The original benchmark (NeurIPS 2024) was extended by RelBench v2 (ICLR 2026 DATA-FM Workshop) into a large-scale repository | T1 | E2 |
| A-12 | 【A】 | **formal-mathfin** 覆盖随机分析（Itô 积分、Itô 公式、Girsanov、鞅表示、SDE）、无套利理论、衍生品定价、固定收益、投资组合理论、风险度量与精算数学 | https://github.com/formal-applied-math/formal-mathfin | It covers stochastic calculus (the Itô integral, Itô's formula, Girsanov's theorem, martingale representation, stochastic differential equations), no-arbitrage theory, derivative pricing, fixed income, portfolio theory, risk measures and actuarial mathematics. | T1 | E2 |
| A-13 | 【A】 | formal-mathfin 以 **blueprint（演绎主干）**组织，结构由单一文件 `docs/taxonomy.toml` 驱动 | https://github.com/formal-applied-math/formal-mathfin | The module directories, the blueprint, the issue labels and the documentation site read the structure from one file, docs/taxonomy.toml. | T1 | E2 |
| A-14 | 【A】 | **OpenMetadata** 把 catalog、lineage、quality、governance 统一进**单一可搜索图**，并提供 **MCP server** 让 AI agent 受治理地访问该上下文 | https://openapps.pro/apps/openmetadata | Open-source metadata platform that unifies data catalog, lineage, quality, and governance into a single searchable graph, with an MCP server that gives AI agents governed access to that context. | T2 | E2 |
| A-15 | 【A】 | OpenMetadata 官方发布中把 **MCP server** 描述为"任何 AI agent 查询统一元数据图的开放标准方式" | https://blog.open-metadata.org/announcing-openmetadata-1-8-948eb14d41c7 | Model Context Protocol (MCP) server: The open, standard way for any AI agent to query your unified metadata graph. | T1 | E2 |
| A-22 | 【A】 | **WikiContradiction** 把「检测 Wikipedia 自相矛盾文章」立为任务并提出首个模型 PCNN（冲突检测外部锚点 ①，承 F2K-DIS-004 备选取证路径） | https://arxiv.org/abs/2111.08543 | Self-contradiction is one of the low-quality article types in Wikipedia. In this work, we propose a task of detecting self-contradiction articles in Wikipedia. … we present the first model, Pairwise Contradiction Neural Network (PCNN), to not only effectively identify self-contradiction articles, but also highlight the most contradiction pairs of contradiction sentences. | T1 | E2 |
| A-23 | 【A】 | **ContraDoc** 是首个研究长文档自相矛盾的跨域人工标注数据集（冲突检测外部锚点 ②） | https://arxiv.org/abs/2311.09182 | we introduce ContraDoc, the first human-annotated dataset to study self-contradictions in long documents across multiple domains, varying document lengths, self-contradictions types, and scope. | T1 | E2 |
| A-24 | 【A】 | **FinanceBench** 含 10,231 个问句、覆盖 40 家美股公开公司与其 361 份公开披露（2015–2023），官方公开 150 条样本用例 | https://arxiv.org/abs/2311.11944 | It comprises 10,231 questions about publicly traded companies, with corresponding answers and evidence strings. It covers 40 companies that are publicly traded in the USA and 361 public filings, released between 2015 and 2023, including 10Ks, 10Qs, 8Ks, and Earnings Reports. … on a sample of 150 cases from FinanceBench, and manually review their answers (n=2,400). | T1 | E2 |
| A-25 | 【A】 | **FinQA** 含 8,281 个专家标注金融问答对；基于 S&P 500 公司 1999–2019 年公开财报（经 FinTabNet 数据集收集）构建，12,719 页入选标注 | https://arxiv.org/abs/2109.00122 | This paper introduces FinQA, a expert-annotated dataset that contains 8,281 financial QA pairs, along with their numerical reasoning processes. … We develop FinQA based on the publicly available earnings reports of S&P 500 companies from 1999 to 2019, collected in the FinTabNet dataset Zheng et al. (2021). … As a result, a total of 12,719 pages were selected for further annotation. | T1 | E2 |
| A-26 | 【A】 | **FinTabNet 由 GTE 论文创建**（对 PubTabNet 增补单元格结构标注）；它是 FinQA 的**上游数据来源**而非配套产物 | https://arxiv.org/abs/2005.00589 | We use this to enhance PubTabNet with cell labels and create FinTabNet, real-world and complex scientific and financial datasets with detailed table structure annotations to help train and test structure recognition. | T1 | E2 |
| A-27 | 【A】 | **FinTruthQA** 含 6,000 条真实金融问答，按四类披露质量判据人工标注（问题识别 / 问题相关性 / 回答可读性 / 回答相关性） | https://arxiv.org/abs/2406.12009 | FinTruthQA comprises 6,000 real-world financial Q&A entries, each manually annotated based on four key evaluation criteria: question identification, question relevance, answer readability, and answer relevance. | T1 | E2 |
| A-28 | 【A】 | **ALCE**（EMNLP 2023）是首个 LLM 引文生成评测基准，官方指标为 citation recall 与 citation precision | https://arxiv.org/abs/2305.14627 | We propose ALCE, the first benchmark for Automatic LLMs' Citation Evaluation. … We evaluate citation qualities using two metrics: (1) citation recall, which determines if the output is entirely supported by cited passages, and (2) citation precision, which identifies any irrelevant citations. | T1 | E2 |
| A-29 | 【A】 | **FActScore**（EMNLP 2023）把生成拆解为原子事实并计算受可靠知识源支持的百分比；自动估计与人工评估误差 < 2% | https://arxiv.org/abs/2305.14251 | we introduce FACTSCORE, a new evaluation that breaks a generation into a series of atomic facts and computes the percentage of atomic facts supported by a reliable knowledge source. … we also introduce an automated model that estimates FACTSCORE using retrieval and a strong language model, with less than a 2% error rate. | T1 | E2 |
| A-30 | 【A】 | **RelBench 原文的时间泄漏表述**为「推理期遮蔽 test_timestamp 系统性避免 test time data leakage + temporal neighbor sampling 避免训练验证期 time leakage」；全文无 leakage-safe 字样 | https://arxiv.org/abs/2407.20060 | hides data after test_timestamp during inference to systematically avoid test time data leakage (Kapoor and Narayanan, 2023), and uses an elegant solution proposed by Fey et al. (2024) to avoid time leakage during training and validation through temporal neighbor sampling. … In general, it is the designers responsibility to avoid time leakage. | T1 | E2 |
| A-31 | 【A】 | **DeepOnto 官方仓库** = `github.com/KRR-Oxford/DeepOnto`（PyPI 官方元数据 Repository 字段 + GitHub API 双重证实；论文 = arXiv 2307.03067） | https://github.com/KRR-Oxford/DeepOnto | 'Repository': 'https://github.com/KRR-Oxford/DeepOnto'（PyPI deeponto 0.9.3 元数据）… A package for ontology engineering with deep learning and language models.（GitHub API description 读数） | T1 | E2 |
| A-32 | 【A】 | 现行版本 **marker 2.1.5**、**paddleocr 3.8.0**（PyPI 官方 JSON API 机读页；原版本假设 v1.6+ / 3.1 已过时） | https://pypi.org/pypi/marker/json + https://pypi.org/pypi/paddleocr/json | "version": "2.1.5" … "version": "3.8.0" | T1 | E2 |
| A-33 | 【A】 | **四家学术 API 现行限流**：arXiv 官方建议连发间隔 3 秒；CrossRef Metadata Plus 64 req/s + 并发 16；OpenAlex 无 key 档 10 req/s（2026-06-27 前为 100 req/s）；Semantic Scholar 未认证全局共享 1000 req/s、API key 引入级 1 RPS | https://info.arxiv.org/help/api/user-manual.html + https://www.crossref.org/documentation/metadata-plus/ + https://docs.openalex.org/how-to-use-the-api/rate-limits-and-authentication + https://www.semanticscholar.org/product/api | In cases where the API needs to be called multiple times in a row, we encourage you to play nice and incorporate a 3 second delay in your code. … Rate limit: 64 requests per second, concurrency limit: 16 simultaneous requests. … Until 27 June 2026 every caller could send 100 requests per second; older copies of these docs say 100. … All requests \| 10 \| 30 \| 50 \| 50（OpenAlex 现行限速表行，\| 为单元格分隔转义）… they are rate-limited to 1000 requests per second shared among all unauthenticated users. … The introductory rate limit for an API key is 1 RPS on all endpoints. | T1 | E2 |
| A-34 | 【A】 | **BGE-M3 模型卡 Specs 表**：维度 1024、序列长 8192 | https://modelscope.cn/models/BAAI/bge-m3 | [BAAI/bge-m3](https://huggingface.co/BAAI/bge-m3) \| 1024 \| 8192 \| multilingual; unified fine-tuning (dense, sparse, and colbert) from bge-m3-unsupervised（模型卡 Specs 表行，\| 为单元格分隔转义） | T1 | E2 |
| A-35 | 【A】 | **FIBO 官方仓库**：EDM Council 托管、OMG 标准化；域团队持续修订、GitHub 载体、**季度正式发布**；以 **OWL** 构建；最新 release = Q3 2026（2026-10-20）；本体域目录 10 个（BE / BP / CAE / DER / FBC / FND / IND / LOAN / MD / SEC） | https://github.com/EDMCouncil/fibo | FIBO is hosted and sponsored by the Enterprise Data Management Council (EDMC) and is standardized by the Object Management Group (OMG) … Revisions are made on a continuous basis by several teams addressing specific domain areas (e.g., securities, derivatives, indices, and so forth), available in GitHub, with formal updates published quarterly. … FIBO is developed as an ontology in the Web Ontology Language (OWL). | T1 | E2 |
| A-36 | 【A】 | **FIRE 的 13 类实体与 18 类关系规范枚举**（官方仓 `fire/data/fire_types.json`，键集合经 `python json.load` 机械枚举 = 13 + 18）：实体 = Action / BusinessUnit / Company / Date / Designation / FinancialEntity / GeopoliticalEntity / Location / Money / Person / Product / Quantity / Sector；关系 = ActionBuy / Actionin / ActionMerge / ActionSell / Actionto / Constituentof / Designation / Employeeof / Locatedin / Productof / Propertyof / Quantity / Sector / Subsidiaryof / Value / ValueChangeDecreaseby / ValueChangeIncreaseby / Valuein | https://github.com/hmhamad/FIRE（fire/data/fire_types.json，经 GitHub API raw 取回） | "entities": {"Action": {"short": "Action", "verbose": "Action"}, "BusinessUnit": {"short": "BusinessUnit", "verbose": "BusinessUnit"}, "Company": {"short": "Company", "verbose": "Company"}, … "Sector"（13 键）；"relations": {"ActionBuy": …, "ValueChangeIncreaseby": …}（18 键）——拼写依官方仓（小写 i/o 形态，如 Actionin / Constituentof）；论文正文引文中另见驼峰形（ConstituentOf 等），两种形态同篇并存 | T1 | E2 |
| A-37 | 【A】 | **FIBO 十域的官方域名行**（README 目录表首句逐域摘录）：BE = FIBO Business Entities、BP = Business Process、CAE = Corporate Actions and Events、DER = Derivatives、FBC = Financial Business and Commerce、FND = Foundations、IND = FIBO Indices and Indicators、LOAN = FIBO Loan、MD = Market Data、SEC = FIBO Securities | https://github.com/EDMCouncil/fibo（README，经 GitHub API raw+json 取回） | belonging to the FIBO Business Entities (BE) Domain … belonging to the Business Process (BP) domain … belonging to the Corporate Actions and Events (CAE) domain … belonging to the Derivatives (DER) Domain … belonging to the Financial Business and Commerce domain … belonging to the Foundations (FND) domain … belonging to the FIBO Indices and Indicators (IND) Domain … belonging to the FIBO Loan (LOAN) domain … belonging to the Market Data (MD) domain … belonging to the FIBO Securities (SEC) domain | T1 | E2 |
| A-38 | 【A】 | **SecAlign**（Chen 等，UC Berkeley / Meta FAIR，arXiv:2410.05451v3）：基于**偏好优化**的提示注入防御——构造「提示注入输入 + 安全输出 + 不安全输出」偏好数据集训练 LLM 偏好安全输出；为首个把多种提示注入攻击成功率降至 **<10%** 的已知方法，对训练期未见的更强攻击仍泛化（另载 ACM DOI 10.1145/3719027.3744836——会议录用迹象，未直取 ACM 载体，按 arXiv 页判 Q2；升 Q1 须另取正式录载体） | https://arxiv.org/abs/2410.05451 | Adversarial prompts can be injected into external data sources to override the system's intended instruction and instead execute a malicious instruction. … This provides the first known method that reduces the success rates of various prompt injections to <10%, even against attacks much more sophisticated than ones seen during training. | T1 | E2 |
| A-39 | 【A】 | **StruQ**（Chen 等，arXiv:2402.06363v2）：**结构化查询**防御——把提示词与用户数据**分离为双通道**；在指令微调数据集的数据段注入指令样本并微调模型**忽略**之；显著提升抗提示注入性、效用损失小或无（代码开源 Sizhe-Chen/StruQ） | https://arxiv.org/abs/2402.06363 | Structured queries separate prompts and data into two channels. … To do so, we augment standard instruction tuning datasets with examples that also include instructions in the data portion of the query, and fine-tune the model to ignore these. Our system significantly improves resistance to prompt injection attacks, with little or no impact on utility. | T1 | E2 |
| A-40 | 【A】 | **WebInject**（Wang 等，Duke，arXiv:2505.11717v4）：对 MLLM web agent 的提示注入攻击——向网页渲染后的**原始像素值**添加扰动，经截图映射诱导 agent 执行攻击者指定动作；以神经网络近似不可微映射 + 投影梯度下降求解 | https://arxiv.org/abs/2505.11717 | Our attack adds a perturbation to the raw pixel values of the rendered webpage. … the perturbation induces the web agent to perform the attacker-specified action. | T1 | E2 |
| A-41 | 【A】 | **WARD**（Cao 等，arXiv:2605.15030v1）：web agent 提示注入的 **guard 模型**防御——WARD-Base 大规模数据集（约 **177K** 样本、719 个高流量 URL/平台）+ WARD-PIG 守卫定向攻击集 + A3T 自适应对抗训练；OOD 基准近满分召回、低误报、无额外延迟 | https://arxiv.org/abs/2605.15030 | we propose WARD (Web Agent Robust Defense against Prompt Injection), a practical guard model for secure and efficient web agents. … WARD-Base, a large-scale dataset with around 177K samples collected from 719 high-traffic URLs and platforms | T1 | E2 |
| A-42 | 【A】 | **OWASP GenAI LLM Top 10 (2025) LLM01: Prompt Injection**：提示注入漏洞 = 用户提示以非预期方式改变 LLM 的行为或输出；注入**无需人类可见 / 可读**，只要内容被模型解析即可生效；漏洞存在于模型处理提示词的方式 | https://genai.owasp.org/llmrisk/llm01-prompt-injection/ | A Prompt Injection Vulnerability occurs when user prompts alter the LLM’s behavior or output in unintended ways. … prompt injections do not need to be human-visible/readable, as long as the content is parsed by the model. | T1 | E2 |
| A-43 | 【A】 | **OWASP GenAI LLM Top 10 (2025) LLM02: Sensitive Information Disclosure**：敏感信息涵盖 PII、**金融细节**、健康记录、机密业务数据、安全凭证与法律文档；LLM 尤其在嵌入应用时存在经输出暴露敏感数据 / 专有算法 / 机密细节的风险 | https://genai.owasp.org/llmrisk/llm022025-sensitive-information-disclosure/ | Sensitive information can affect both the LLM and its application context. This includes personal identifiable information (PII), financial details, health records, confidential business data, security credentials, and legal documents. … LLMs, especially when embedded in applications, risk exposing sensitive data, proprietary algorithms, or confidential details through their output. | T1 | E2 |
| A-44 | 【A】 | **dbt MetricFlow 官方 README**（dbt-labs 官方仓，经 GitHub API raw 取回）：MetricFlow = 语义层——**以代码承载并管理全部指标逻辑**；把指标定义**编译为清晰、可复用的 SQL**，按维度分析时保证一致且准确的结果；指标请求编译为基于数据流的查询计划并翻译为引擎特定 SQL | https://github.com/dbt-labs/metricflow | Build and maintain all of your metric logic in code. … MetricFlow is a semantic layer that simplifies defining and managing metrics. It compiles these metric definitions into clear, reusable SQL, ensuring consistent and accurate results when analyzing data by relevant attributes (dimensions). | T1 | E2 |
| A-45 | 【A】 | **dbt Semantic Layer 指标契约官方属性参考**（dbt 官方文档源文件 metric-properties.md，经 GitHub API raw 取回）：指标按五型分类（simple / cumulative / ratio / derived / conversion）；最新 YAML spec 在启用语义建模的模型上以顶层 `metrics` 列表定义（与 `semantic_model`、`columns` 并列），**类型特有设置为每指标顶层键**——Simple 型含 agg / expr / time_granularity / fill_nulls_with、Derived 型含 expr + input_metrics、Ratio 型含 numerator / denominator ⇒ 概念标识（name / label / description）与计算口径（type + agg / expr / filter）**结构分离** | https://github.com/dbt-labs/docs.getdbt.com/blob/main/website/docs/reference/metric-properties.md | Property reference for Semantic Layer metrics: simple, cumulative, ratio, derived, and conversion. … In the latest YAML spec, you can define metrics on a model that has semantic modeling enabled. Add a top-level `metrics` list alongside `semantic_model` and `columns` (metrics are not nested under `semantic_model`). Type-specific settings are top-level keys on each metric. | T1 | E2 |
| A-46 | 【A】 | **GitHub Actions 官方文档「About continuous integration」**：CI = 要求**频繁提交代码到共享仓库**的软件实践；提交时可**持续构建并测试**以确保提交不引入错误——测试可含代码 linter（风格检查）、安全检查、代码覆盖率、功能测试等（CI 门禁检查项清单——DESIGN §8.7.1 七项 CI 检查的工程实践对标） | https://docs.github.com/en/actions/automating-builds-and-tests/about-continuous-integration | Continuous integration (CI) is a software practice that requires frequently committing code to a shared repository. … When you commit code to your repository, you can continuously build and test the code to make sure that the commit doesn't introduce errors. | T1 | E2 |
| A-47 | 【A】 | **Creative Commons BY-SA 4.0 官方 Deed**：**ShareAlike 条款**——对材料演绎 / 变换 / 二次创作后的贡献须**以与原作相同的许可**分发；No additional restrictions——不得施加法律条款或技术措施限制他人行使许可允许的任何行为（「派生继承源约束」（V1.1-15）的标准化先例） | https://creativecommons.org/licenses/by-sa/4.0/ | ShareAlike — If you remix, transform, or build upon the material, you must distribute your contributions under the same license as the original. … No additional restrictions — You may not apply legal terms or technological measures that legally restrict others from doing anything the license permits. | T1 | E2 |
| A-48 | 【A】 | **SemVer 2.0.0 官方规范**：版本号 MAJOR.MINOR.PATCH 三段递增——**不兼容 API 变更 → MAJOR**、向后兼容功能新增 → MINOR、向后兼容缺陷修复 → PATCH；使用 SemVer 的软件**必须声明公共 API**（DESIGN §7.2 破坏性变更判定与四条版本线 SemVer 的规范源头） | https://semver.org/ | Given a version number MAJOR.MINOR.PATCH, increment the: MAJOR version when you make incompatible API changes MINOR version when you add functionality in a backward compatible manner PATCH version when you make backward compatible bug fixes … Software using Semantic Versioning MUST declare a public API. | T1 | E2 |
| A-49 | 【A】 | **Kubernetes Deprecation Policy 官方文档**：K8s API 是一组「API groups」、**每个 API 组独立版本化**；Rule #1——API 元素**只能通过提升 API 组版本移除**，已加入某版本者不得在该版本内移除或显著改变行为（API 版本解耦与破坏性变更控制的工程标杆先例——DESIGN §7.2 消费者契约对标） | https://kubernetes.io/docs/reference/using-api/deprecation-policy/ | The Kubernetes API is actually a set of APIs, called "API groups", and each API group is independently versioned. … Rule #1: API elements may only be removed by incrementing the version of the API group. Once an API element has been added to an API group at a particular version, it can not be removed from that version or have its behavior significantly changed, regardless of track. | T1 | E2 |
| A-50 | 【A】 | **Kalkbrener & Packham「A Markov approach to credit rating migration conditional on economic states」**（arXiv:2403.14868，q-fin）：以马尔可夫链框架**正式化并分析评级哲学**——**point-in-time（PIT）与 through-the-cycle（TTC）**评级，且 PIT / TTC 评级的构造在 Merton 型企业价值过程上演示——金融域 PIT 语义（时点可知性信息集）的学术正式化锚点（DESIGN §3.8 已知性与生效性分离 / G1-PIT known_at ≤ as_of 的外部对标） | https://arxiv.org/abs/2403.14868 | We use the mathematical framework to formalise and analyse different rating philosophies, such as point-in-time (PIT) and through-the-cycle (TTC) ratings. … Finally, the construction of PIT and TTC ratings is illustrated on a Merton-type firm-value process. | T1 | E2 |
| A-51 | 【A】 | **AlgoXpert Alpha Research Framework**（arXiv:2603.09219）：量化策略三段协议——IS（稳定参数域）→ **WFA 滚动窗 + purge gaps 以减少信息泄漏**（多数通过 + 灾难否决）→ **OOS 严格参数锁定**下测试、不再调参——回测信息泄漏的协议化处理（与 G1-PIT 拒绝隐式越界同族） | https://arxiv.org/abs/2603.09219 | Walk Forward Analysis (WFA) using rolling windows and purge gaps to reduce information leakage, supported by majority pass and catastrophic veto rules … Out of Sample (OOS) testing under strict parameter lock with no further tuning. | T1 | E2 |
| A-52 | 【A】 | **Maier-Paape & Platen「Backtest of Trading Systems on Candle Charts」**（arXiv:1412.5558）：仅 candle 数据可用时的回测计算设计——**特别强调不可决 / 不可唯一判定的情形**并给出处理策略——回测数据时点歧义的显式处理（与 G1-PIT「隐式取最新值 → REJECT」同构：歧义显式化而非隐式假设） | https://arxiv.org/abs/1412.5558 | In this paper we try to design the necessary calculation needed for backtesting trading systems when only candle chart data are available. … We lay particular emphasis on situations which are not or not uniquely decidable and give possible strategies to handle such situations. | T1 | E2 |
| A-53 | 【A】 | **PRISMA 2020 声明官方页**（prisma-statement.org，PRISMA Executive）：PRISMA 2020 = 系统综述与 meta 分析的**报告规范**——statement paper（报告指南研发过程描述 + 条目与子条目 checklist）+ expanded checklist（逐条目报告建议）+ abstract checklist + 原始与更新综述模板流程图——证据综合过程**结构化、清单化、可逐项核查**的标准化先例（对标 DESIGN §2.7：族级汇总面必须显式——Q3 命中 family 须给出成员数 / 方向一致率 / 异质性 / 发表偏差的结构化汇总，不得只摘一条；承载于 EQUATOR Network） | https://www.prisma-statement.org/prisma-2020 | PRISMA 2020 consists of a statement paper , which includes a description of how the reporting guideline was developed and presents a checklist of items and sub-items, an expanded checklist that details reporting recommendations for each item/sub-item, an abstract checklist , and template flow diagrams for original and updated reviews. … Users are advised to read the PRISMA 2020 statement paper in conjunction with the explanation and elaboration paper , which provides exemplars of good reporting and explanations to enhance the use, understanding and dissemination of PRISMA 2020. | T1 | E2 |
| A-54 | 【A】 | **Cochrane Handbook for Systematic Reviews of Interventions 第 13 章「Assessing risk of bias due to missing evidence」**（training.cochrane.org，Page / Higgins / Sterne）：**非发表偏倚（non-reporting bias）权威定义**——报告决策（如何 / 何时 / 何处报告合格研究的结果）受 P 值 / 效应量 / 方向影响 ⇒ 证据系统性缺席；funnel plot（及其不对称检验）仅在 protocols / trials registers 大多不可得时作为识别证据、且有 well-documented limitations——「显著结果过滤 → 系统性证据缺失」与检验方法边界的外部方法学锚点（对标 DESIGN §2.7：null result 一等公民——「未报告」必须记为未报告、不得记为零效应；族级汇总的发表偏差警示列） | https://training.cochrane.org/handbook/current/chapter-13 | Systematic reviews seek to identify all research that meets the eligibility criteria. However, this goal can be compromised by ‘non-reporting bias’: when decisions about how, when or where to report results of eligible studies are influenced by the P value, magnitude or direction of the results. … Funnel plots (and the tests used for examining funnel plot asymmetry) may help review authors to identify evidence of non-reporting biases in cases where protocols or trials register records were unavailable for most studies. However, they have well-documented limitations. | T1 | E2 |
| A-55 | 【A】 | **Cochrane Handbook 第 15 章「Interpreting results and drawing conclusions」**（training.cochrane.org，Cochrane GRADEing Methods Group）：**GRADE 证据确信度分级**——结论措辞由效应估计 × 证据确信度共同决定（Table 15.6.b 建议叙述措辞）；置信区间（不精确性）只是影响效应估计总体不确定性的域之一、与 indirectness 等其他 GRADE 域同级——**证据体级分级进入结论措辞、多域共定不确定性**的方法学锚点（对标 DESIGN §2.7：族级证据等级——成员数 / 方向一致率 / 异质性 / 发表偏差多因子定级 + Q3 回答按等级措辞） | https://training.cochrane.org/handbook/current/chapter-15 | Table 15.6.b suggests narrative statements for drawing conclusions based on the effect estimate from the meta-analysis and the certainty of the evidence. … The confidence interval (and imprecision) is only one domain that influences overall uncertainty about effect estimates. Uncertainty resulting from imprecision (i.e. statistical uncertainty) may be no less important than uncertainty from indirectness, or any other GRADE domain, in the context of decision making (Schünemann 2016). | T1 | E2 |
| A-56 | 【A】 | **Bird-Interact 论文「Bird-Interact: Re-imagining Text-to-SQL Evaluation for Large Language Models via Lens of Dynamic Interactions」**（arXiv:2510.05318，HTML 版）：动态交互 text-to-SQL 评测——歧义类基线 87.7%–92.3% 而 **UNA（unanswerable）类问题基线准确率低至 32.6%**、函数驱动方法升至 87.3%–97.3%——「不可答问题的显式区分」与评测成绩原文的承载（假设 H2 升级素材：名次 / 成绩取论文结果表述而非 JS 渲染的在线榜单——与可答性评估结论同族） | https://arxiv.org/html/2510.05318 | achieving between 87.7% and 92.3% accuracy with the baseline approach. However, they struggle significantly with UNA (unanswerable) questions, where baseline accuracy drops as low as 32.6% for some backbones. … our function-driven approach substantially mitigates this weakness, consistently achieving between 87.3% and 97.3% accuracy on UNA questions. | T1 | E2 |
| A-57 | 【A】 | **BEAVER 论文**（arXiv:2409.02038，HTML 版）：企业级多智能体 text-to-SQL 评测——**SOTA agentic 框架 + GPT-5.2 仅 10.8% 执行准确率**、oracle 子任务注释提至 30.1%（子任务分解为主要瓶颈）——评测难度的成绩原文（H2 升级素材：名次表述取论文正文与摘要而非在线榜单） | https://arxiv.org/html/2409.02038 | state-of-the-art agentic frameworks using the advanced model GPT-5.2 achieve only 10.8% accuracy. When provided with all subtask annotations as oracle hints, accuracy increases to 30.1% … Even advanced agentic methods using the advanced model GPT-5.2 struggle on subtasks and achieve only 10.8% execution accuracy. When provided with all subtask annotations as oracle hints, execution accuracy improves dramatically to 30.1%, indicating that these subtasks represent key bottlenecks. | T1 | E2 |
| A-58 | 【A】 | **ODCS v3.2.0 官方页 schema 机械化与契约字段级示例**（bitol.io/odcs）：契约 schema 经 SchemaStore.org 发布、IDE 识别 `*.odcs.yaml`、同一 schema 驱动 CI 检查；契约字段级示例 name / domain / dataProduct / description / purpose / limitations / usage——数据契约**字段级结构**的官方承载（H13 映射素材：canonical Document / Table 记录与 ODCS 契约描述段 / schema 段逐字段对齐） | https://bitol.io/odcs | a contract is validated, autocompleted and linted as you type — and the same schema powers CI checks. The schema is also published at SchemaStore.org, so editors and IDEs that use the catalogue recognise “*.odcs.yaml” files without manual setup. … name: orders_contract # [F] domain: sales # [G] dataProduct: order-analytics # [H] description: # [I] purpose: Orders placed through the e-commerce storefront. limitations: Cancelled orders are excluded. usage: Revenue reporting and fulfilment analytics. | T1 | E2 |
| A-59 | 【A】 | **OpenMetadata Standards 官方文档**（docs.open-metadata.org）：JSON Schemas + RDF/OWL 本体 + API 规范三合一、**700+ JSON Schemas 覆盖 entities / relationships / events / configuration**（实体面 = Tables / Glossaries / Tags / Classifications / Data Products / Domains）——外部数据契约 schema 的字段级与实体级对照面（H13 映射素材：EntityRecord ↔ OMD Glossary Term / Tag、Table ↔ OMD Table） | https://docs.open-metadata.org/main-concepts/metadata-standard/schemas | OpenMetadata Standards is the community-driven home for the schemas and ontologies behind OpenMetadata. It provides the canonical JSON Schemas, RDF/OWL models, and API specifications that power data cataloging, governance, lineage, quality, and observability. … Comprehensive coverage : 700+ JSON Schemas spanning entities, relationships, events, and configuration. | T1 | E2 |
| A-60 | 【A】 | **KQA Pro 论文「KQA Pro: A Dataset with Explicit Compositional Programs for Complex Question Answering over a Sparse Knowledge Base」**（arXiv:2007.03875，HTML 版）：KB 问答的**显式问题类型学（QueryName / SelectBetween 等）与 KoPL 组合函数族**；**qualifier knowledge——限定词三元组**（如 ((实体, 谓词, 值), point in time, 时点)、键值对限定）——查询分类学的外部对标（DA-11：Q1 纯数据 ↔ 事实获取族函数、**Q2 口径 ↔ qualifier knowledge 同构**——时点 / 单位 / 条件限定显式化为键值） | https://arxiv.org/html/2007.03875v4 | multiple question types ( e.g. , QueryName , SelectBetween , etc. ). By composing the finite functions into a KoPL program … Qualifier knowledge , the triple whose head is a relational or literal triple, e.g. , ((LeBron James, drafted by, Cleveland Cavaliers), point in time, 2003) . A qualifier also has a key and a value. | T1 | E2 |
| A-61 | 【A】 | **W3C SKOS Reference**（w3.org/TR/skos-reference/）：skos:broader / skos:narrower 的**直接层级链接断言定义**（仅用于断言两个 SKOS 概念间的直接即紧邻层级链接）与 narrowMatch 映射属性族——受控词表概念层级关系的标准承载（H14 / T2 维度：SKOS 概念标签治理的标准锚点） | https://www.w3.org/TR/skos-reference/ | A triple <A> skos:broader <B> asserts that <B> , the object of the triple, is a broader concept than <A> , the subject of the triple. Similarly, a triple <C> skos:narrower <D> asserts that <D> , the object of the triple, is a narrower concept than <C> , the subject of the triple. By convention, skos:broader and skos:narrower are only used to assert a direct (i.e., immediate) hierarchical link between two SKOS concepts. | T1 | E2 |
| A-62 | 【A】 | **FActScore 论文实测值域**（arXiv:2305.14251，HTML 版）：PerplexityAI（以直接复制正确维基百科页面的方式工作）实测 FActScore **71.5%**——开放生成类事实性指标的 SOTA 级实测值（可及外部检索的系统上限），正文分析同证「尽管接入搜索引擎仍低于预期」——H7 的外部实测值域对照锚点：证明本仓 §8.1 阈值（0.90 / 0.95 / 0.85）所在的结构化抽取任务面与生成类指标不可直接对照，阈值校准仍须 gold set 实测 | https://arxiv.org/html/2305.14251 | directly copying the text from the correct Wikipedia page, attains a FActScore of 71.5%. … One of the surprising findings in our empricial analysis is that a FActScore of PerplexityAI (71.5%) is lower than expected despite having access to the search engine. | T1 | E2 |

> **P-011 取证轮注记（2026-12-24）**：① **证伪如实登记**——原 H-5 版本假设（Marker v1.6+ / PaddleOCR 3.1）与现行官方版本不符（A-32）；原 H-6 的四个旧限流值中 CrossRef 50 req/s、OpenAlex 100k/day、Semantic Scholar 100/5min 均未见于现行官方文档（A-33 按现行实值登记，仅 arXiv 3 秒建议现行成立）；原 H-15「RelBench 原文使用 leakage-safe」经全文机械探针证伪（命中 0，A-30 按实际表述登记）。② FinanceBench 论文正文「361 public filings」与附录「There are 360 documents in total」存在原文自差，两处均如实登记。③ FinQA「2.8k 份财报」未见于原文（原文规模表述为 S&P 500 公司 1999–2019 财报、12,719 页），该数字不升级、退出断言面。④ BGE-M3 维度的一手载体是模型卡而非论文正文（A-34）；`huggingface.co` 本机 TLS 阻断，经 BAAI 官方分发渠道 ModelScope 取同源模型卡。⑤ A-35 的 release 读数来自 GitHub Releases API（`master_2026Q3` / "Q3 2026 Release" / 2026-10-20T20:02:05Z），域目录 10 个来自 README 目录表第一列机械枚举。⑥ 本轮全部引文另经 **curl + `grep -F` 机械逐字复验**（HTML 实体如 S&P、撇号与行内标签按解码后正文比对；表格单元格分隔符在本文档表格内以 `\|` 转义）。
> **P-032 调研轮注记（2026-12-25）**：A-38 ~ A-43 六条引文均以 curl 静态直取载体页（arXiv abs 页 / OWASP LLM Top 10 专页）后按解码正文比对、`grep -F` 机械逐字复验；SecAlign 另载 ACM DOI 10.1145/3719027.3744836（会议录用迹象），本轮未直取 ACM DL 载体，按 arXiv 页载体判 Q2——升 Q1 须另取正式录载体。NIST AI 600-1 官方介绍页为 JS 渲染空壳（静态抓取无正文），登记为未直取项、不引。
> **P-033 调研轮注记（2026-12-25）**：A-44 / A-45 引文均以 curl 经 GitHub API raw 静态直取官方仓文件（dbt-labs/metricflow README.md + dbt-labs/docs.getdbt.com 官方文档源文件 metric-properties.md）后按原文比对、`grep -F` 机械逐字复验；BQL 官方载体不可公开直取（主站 bot-wall / ems 子域均超时、无公开仓库、官方文档需 Terminal 授权、arXiv 无用例论文、archive.org 不可达——探测留痕见 M7 样本 33），按 NIST 先例登记为未直取项、不引；docs.getdbt.com 渲染页为 JS 空壳，本仓取其 GitHub 文档源仓 markdown 源文件为等效一手载体。
> **P-034 合并调研轮注记（2026-12-25）**：A-46 ~ A-49 四条引文均以 curl 静态直取载体页（GitHub Actions 官方文档 / Creative Commons 官方 Deed / semver.org / kubernetes.io 官方文档）后按解码正文比对、`grep -F` 机械逐字复验；取证临时文件用 .html 后缀且用后即删，不进受管面（承样本 33 轮 `_ev_metric_props.md` 临时文件污染 dc_validator 受管面的教训）。
> **P-035 调研轮注记（2026-12-26）**：A-50 ~ A-52 三条引文均以 curl 静态直取 arXiv abs 页后按解码正文比对、`grep -F` 机械逐字复验；金融数据基础设施 PIT 方法论（评级机构 PIT 评级方法论文档 / CRSP point-in-time 数据库文档 / IMF「Rating Through the Cycle」工作论文页）官方载体均不可公开直取（IMF 页 586 字节重定向壳 / 商业站点 bot-wall / 登录墙——探测留痕见 M7 样本 37），按 NIST 先例登记为未直取项、不引。
> **P-036 调研轮注记（2026-12-26）**：A-53 ~ A-55 三条引文均以 curl 静态直取官方页（prisma-statement.org / training.cochrane.org 手册 13 章、15 章）后按解码正文比对、`grep -F` 机械逐字复验；PRISMA 2020 statement 论文全文页（systematicreviewsjournal.biomedcentral.com）503 阻断、BMJ 版 403 阻断——以 PRISMA 官方声明页为载体登记（EQUATOR Network 承载页同步抓取留痕）；PROSPERO（crd.york.ac.uk，约克大学 CRD）为 React SPA 壳（1350 字节骨架页）、GRADE 工作组官网（gradeworkinggroup.org）连接失败——探测留痕见 M7 样本 38，均按 NIST 先例登记为未直取项、不引。
> **P-037 调研轮注记（2026-12-27）**：A-56 ~ A-61 六条引文均以 curl 静态直取官方页（arXiv HTML 版 ×3 / bitol.io / docs.open-metadata.org / w3.org TR）后按解码正文比对、`grep -F` 机械逐字复验；GICS（MSCI 页 1933 字节 JS 壳）、ISO 3166-1（iso.org 403）、ISO 639-2（loc.gov 403）、Semantic Scholar API（持续 429 限流）不可静态直取——探测留痕见 M7 样本 41，按 NIST 先例登记为未直取项、不引。

### 2.2 外部二手权威（T2）

| 编号 | 等级 | 断言 | 来源 | 原文引文 | 分层 | 取证 |
|------|------|------|------|---------|------|------|
| A-16 | 【A】 | **FIBO** 以 OWL 构建、以 RDF 格式发布，同时提供词汇表与数据字典，由开放社区**按季度发布** | https://www.dawiso.com/glossary/fibo | It is built in OWL, published in RDF formats and also as a vocabulary and a data dictionary, and released quarterly by an open community (latest: Q3 2026). | T2 | E2 |

> **A-16 的降级说明（P-011 取证轮更新）**：来源为权威术语表（T2），按双源规则本条**不得单独支撑阻断性断言**，只作命名对齐的参考依据（见 B-8）。FIBO 官方仓库原文已于取证轮取得（**A-35**）：证实 OWL 构建、季度正式发布与域目录组织；但官方 README **无「RDF」字样**（机械探针计数 = 0）⇒ 本条 T2 引文中的 "published in RDF formats" 表述**未获官方原文证实**，不得据官方面引用。

### 2.3 本机可复算事实（E1）

> 取证方式：PowerShell `Test-Path` / `Get-ChildItem` / `Get-Item`，**可原样重放**；逐条的复算协议、期望读数、判读规则与内容锚见 **§2.4（A-E1 三要素登记，承上游 ADR-0012 裁定）**。

| 编号 | 等级 | 断言 | 位置 | 读数 | 分层 | 取证 |
|------|------|------|------|------|------|------|
| A-17 | 【A】 | `%PAPER_ROOT%\paper_cli\` 是**可运行的完整实现**（含子包与测试），非仅规范文档 | `%PAPER_ROOT%\paper_cli` | 递归**源文件** **45** 个（排除 `__pycache__` 字节码；含缓存口径 84）、直接子目录 **4** 个 | T1 | E1 |
| A-18 | 【A】 | `%PAPER_ROOT%\pilot_distill\nli_equivalence.py` 存在且体量可观（NLI 等价性判定实现） | `%PAPER_ROOT%\pilot_distill\nli_equivalence.py` | **37,482** 字节 | T1 | E1 |
| A-19 | 【A】 | `%TEXTBOOK_ROOT%` 具备**三门禁 + 判决器 + 图校验 + 审计台账**与 LinkML 式 schema 共 5 件可复用资产 | `%TEXTBOOK_ROOT%\scripts\gatekeeper.py`（13,990 B）、`critic.py`（24,018 B）、`validate_knowledge_graph.py`（28,768 B）、`verification_ledger.py`（5,913 B）、`schemas\math_kg_schema.yaml`（3,725 B） | 5 路径全部存在 | T1 | E1 |
| A-20 | 【A】 | `%SEMANTICA_ROOT%` 具备本体工程三件套（competency questions 评测器 + 命名规范 + 本体评估器） | `%SEMANTICA_ROOT%\semantica\ontology\competency_questions.py`（14,398 B）、`ontology_evaluator.py`（13,619 B）、`naming_conventions.py`（13,559 B） | 3 路径全部存在 | T1 | E1 |
| A-21 | 【A】 | `%SEMANTICA_ROOT%` **不含** FIBO / `ontology_models` 目录，本机无可离线对齐的 FIBO 快照 | `%SEMANTICA_ROOT%\ontology_models` | `Test-Path` = **False** | T1 | E1 |

### 2.4 A-E1 三要素登记（上游 ADR-0012 裁定后补齐，2026-12-24）

> **上游依据**：上游 [源项目·ADR-0012](%SPEC_WORKFLOW_ROOT%/adr/ADR-0012-assertion-a-e1-local-replayable-variant.md) v1.1（`accepted`，受理批 P-190，2026-12-24）裁定 **Q1 是**（A 类证据形式增列 A-E1 本机可复算变体，行内标记与 **A 计数口径不变**）／**Q2 成立子形态、以三要素为界**（上游 E1「第三方可原样重放」定义不变；A-E1 具备 E1 资格 **⇔ 三要素齐备**；缺内容锚不得标 E1）／**Q3 是**（`sources[].url` / `sources[].quote` 可 null = 上游框架内的 B 类依赖源位）。规范落点 = 上游 AEF **v1.5.0 §1.1** + 上游 SPEC_PROCESS **v1.8.2** E1 行。
> **本节作用**：§2.3 的 5 条本机断言此前**只有读数、没有可复算协议与内容锚**（上游受理轮 E2 实测结论 = 需补）。本节按上游三要素逐条补齐，使「A-E1 ⇒ E1」在本仓成立；**A 类标签与 A 计数（21）不变**。

**固定环境（5 条共用）**：Windows 10.0.19045 + PowerShell **5.1.19041.6456**（Desktop 版）+ 读取编码 UTF-8；**零外部依赖**（仅 PowerShell 内建 cmdlet，无需任何第三方包或网络）；**解释器瞬时产物（`__pycache__` 字节码等）不计入读数**（承本仓 CODE_WIKI §2.1 省略规则）。

| 编号 | 复算协议（可复制命令） | 期望读数 | 判读规则 | 内容锚 |
|---|---|---|---|---|
| A-17 | `Get-ChildItem -LiteralPath '%PAPER_ROOT%\paper_cli' -Recurse -File \| Where-Object { $_.FullName -notlike '*\__pycache__\*' }` | **45** 个源文件（直接子目录 4 个） | 计数 = 45 ⇒ 真；≠ 45 ⇒ 资产已变动，该读数失效，须重取锚 | 45 源文件**清单哈希** `1F7B16F0C952A575282D3C2604DC5B8287F9CB1D5C6CA03A31326089E583AB62`（逐文件 SHA-256 排序后取 SHA-256） |
| A-18 | `Get-FileHash -LiteralPath '%PAPER_ROOT%\pilot_distill\nli_equivalence.py' -Algorithm SHA256` | `06C9A6325324C71DAE17B51ADF27E39E8F857C43BBF320C92D20D551E48A56CD`（37,482 B） | 哈希相等 ⇒ 真；不等 ⇒ 内容已变 | 同哈希值即内容锚（非 git 仓，无 commit 可引） |
| A-19 | `git -C '%TEXTBOOK_ROOT%' rev-parse HEAD` + 5 件 `Get-FileHash` | HEAD = `e2b4fbd21438d7d8fe64e99f55c2ab970d79bc20`（branch `master`）；5 件逐文件 SHA-256 见下表 | HEAD 相等且 5 路径 `Test-Path` 全 True ⇒ 真 | **版本库路径 + commit hash** `%TEXTBOOK_ROOT%@e2b4fbd`（工作区仅 4 项**未跟踪**新增，5 件受管资产无未提交改动）+ 5 件清单哈希 `5AB8AC74E9E5053DB972C277363C4606E5EA6EAB25C9090ADD5CDCDC58B63727` |
| A-20 | 3 件 `Get-FileHash`（`competency_questions.py` / `ontology_evaluator.py` / `naming_conventions.py`） | 3 件 SHA-256 见下表；清单哈希 `6FD171FE6438B0F2A04AE2AF8AE1B1DA9987763C131FE12B66FDE01688F79A02` | 3 路径存在且清单哈希相等 ⇒ 真 | 清单哈希（非 git 仓）+ 逐文件 SHA-256 |
| A-21 | `Test-Path -LiteralPath '%SEMANTICA_ROOT%\ontology_models'` + 顶层清单哈希 | `Test-Path` = **False**；顶层 36 项清单哈希 `F10F4DB0E4BFB89FA01FEDACB943896DA476E4F1B80FCD46B16E659B270C3EC1` | `Test-Path` = False 且顶层清单哈希相等 ⇒ 真（**时点断言**：截至该清单快照，`ontology_models` 不存在） | 顶层清单哈希（名 + 类型 + 字节数排序后取 SHA-256） |

**逐文件 SHA-256（A-19 五件 / A-20 三件）**：

| 资产 | 字节 | SHA-256 |
|---|---|---|
| `%TEXTBOOK_ROOT%\scripts\gatekeeper.py` | 13,990 | `3E1159CF6BDC206E1AEB0BC2C413AEEF8B834782A05CB96A00C177987F31ED0C` |
| `%TEXTBOOK_ROOT%\scripts\critic.py` | 24,018 | `A9FB6E8A7ABB8E93BBAC86B785A087BF40EC9CBACF628093B9D206AE757A48C0` |
| `%TEXTBOOK_ROOT%\scripts\validate_knowledge_graph.py` | 28,768 | `E4BAD4E642602D9E653CC1CAE7855835D01242A059FBBD38DFF6F5D8E98195A1` |
| `%TEXTBOOK_ROOT%\scripts\verification_ledger.py` | 5,913 | `FFF2D72179A437A79167FED6918B49206F78E75CDA630F5BE2B0019533E8A3A9` |
| `%TEXTBOOK_ROOT%\schemas\math_kg_schema.yaml` | 3,725 | `0EF5AC4D5D3FB3CEA7A6663F26DA994B0DF4FBA350BE195EE3C407DED8C6351C` |
| `%SEMANTICA_ROOT%\semantica\ontology\competency_questions.py` | 14,398 | `91627FEC4A8D8B80A64A248C334D61DCDB7A9749241368359E216287CF1A39EF` |
| `%SEMANTICA_ROOT%\semantica\ontology\ontology_evaluator.py` | 13,619 | `A09C98AD343F8C04F919DED8329D58D0FFCC3D80662F2EA0D99EF78ADA54C4D5` |
| `%SEMANTICA_ROOT%\semantica\ontology\naming_conventions.py` | 13,559 | `F4101434D10E3428D38A05D398E6CE4798EE0E9EC2D9F9CF2D939175FE7DF6A3` |

> **口径变更留痕（诚实边界）**：A-17 原读数「递归文件 **84** 个」是 2026-08-17 首次实测口径，**含解释器字节码缓存（`__pycache__` 39 个）**，其成立依赖未声明的环境状态 ⇒ 不满足上游 v1.8.2 E1 行「第三方可原样重放」⇒ 本轮按**稳定口径**重述为 **45 个源文件（排除 `__pycache__`）+ 4 个直接子目录**，并以清单哈希作内容锚；84 这一历史口径保留（`84 = 45 源文件 + 39 字节码`），**不删除历史读数**。该口径缺陷由本轮自检检出，已计入 [M7 证据账本](../../docs/M7_EVIDENCE_LOG.md) 样本 14 的形态 II 复发。

---

### 2.5 外部断言质量与处理登记（P-026 / P-027 落地，2026-12-25）

> 逐条承载 57 条外部 A 类断言的 Q 层、独立性组、载体类型、清洗日志、增量四态与 span 锚（P-026 的 T/Q/独立性组 + P-027 的四列；T 层见 §2.1–§2.3 主表，本表不重复）。**主键 = A 编号**——不改动 §2.1–§2.3 主表列结构（`dc_validator` M4 重数依赖主表 `【A】`标记，列存在性属人工对账面）。**Q 层按已取证载体判**：ACL Anthology 正式录 → Q1；arXiv 页（评审状态未经载体证实，不默认 Q1）→ Q2；官方仓 / 官方文档 / 官方 API → Q3；商业主体页 → Q4。**组 ID = 发布主体 slug**（适配层 §2.1）。**清洗日志封闭值域**：`机械探针`（P-011 / P-012 轮 curl + grep -F 取证）/ `直引`（原文逐字直取）/ `存量未回填`。**存量回填**：存量 32 条（P-026 / P-027 轮）全部回填 + P-032 ~ P-037 六轮及 P-037 续轮共新增 25 条，无「存量未回填」残留；M10 / M11 对 2026-12-25 后新增断言生效，存量不追溯（上游 P-173 先例）。

| 编号 | Q | 独立性组 | 载体类型 | 清洗日志 | 增量四态 | span 锚 |
|------|---|---------|---------|---------|---------|--------|
| A-01 | Q3 | nvidia-autoontology | 官方仓库 | 直引 | 新增 | 引文列 |
| A-02 | Q3 | nvidia-autoontology | 官方仓库 | 直引 | 新增 | 引文列 |
| A-03 | Q3 | nvidia-autoontology | 官方仓库 | 直引 | 新增 | 引文列 |
| A-04 | Q1 | odcs | 标准页 | 直引 | 新增 | 引文列 |
| A-05 | Q1 | odcs | 标准页 | 直引 | 新增 | 引文列 |
| A-06 | Q1 | odcs | 标准页 | 直引 | 新增 | 引文列 |
| A-07 | Q3 | openrefine | 官方文档 | 直引 | 新增 | 引文列 |
| A-08 | Q3 | openrefine | 官方文档 | 直引 | 新增 | 引文列 |
| A-09 | Q1 | fire | 论文页（Anthology） | 直引 | 新增 | 引文列 |
| A-10 | Q3 | relbench | 官方仓库 | 直引 | 新增 | 引文列 |
| A-11 | Q3 | relbench | 官方仓库 | 直引 | 新增 | 引文列 |
| A-12 | Q3 | formal-mathfin | 官方仓库 | 直引 | 新增 | 引文列 |
| A-13 | Q3 | formal-mathfin | 官方仓库 | 直引 | 新增 | 引文列 |
| A-14 | Q4 | openapps | 第三方介绍页 | 直引 | 新增 | 引文列 |
| A-15 | Q3 | openmetadata | 官方博客 | 直引 | 新增 | 引文列 |
| A-16 | Q4 | dawiso | 术语表页 | 直引 | 新增 | 引文列 |
| A-22 | Q2 | wikicontradiction | 论文页（arXiv） | 机械探针 | 新增 | 引文列 |
| A-23 | Q2 | contradoc | 论文页（arXiv） | 机械探针 | 新增 | 引文列 |
| A-24 | Q2 | fire | 论文页（arXiv） | 机械探针 | 新增 | 引文列 |
| A-25 | Q2 | finqa | 论文页（arXiv） | 机械探针 | 新增 | 引文列 |
| A-26 | Q2 | fintabnet | 论文页（arXiv） | 机械探针 | 新增 | 引文列 |
| A-27 | Q2 | fintruthqa | 论文页（arXiv） | 机械探针 | 新增 | 引文列 |
| A-28 | Q2 | alce | 论文页（arXiv） | 机械探针 | 新增 | 引文列 |
| A-29 | Q2 | factscore | 论文页（arXiv） | 机械探针 | 新增 | 引文列 |
| A-30 | Q2 | relbench | 论文页（arXiv） | 机械探针 | 新增 | 引文列 |
| A-31 | Q3 | deeponto | 官方仓库 | 机械探针 | 新增 | 引文列 |
| A-32 | Q3 | pypi-marker + pypi-paddleocr | 官方API | 机械探针 | 新增 | 引文列 |
| A-33 | Q3 | arxiv-api + crossref + openalex + s2-api | 官方文档 | 机械探针 | 新增 | 引文列 |
| A-34 | Q3 | bge-modelscope | 模型卡 | 机械探针 | 新增 | 引文列 |
| A-35 | Q3 | fibo-github | 官方仓库 | 机械探针 | 新增 | 引文列 |
| A-36 | Q3 | fire | 官方仓库 | 机械探针 | 新增 | 引文列 |
| A-37 | Q3 | fibo-github | 官方仓库 | 机械探针 | 新增 | 引文列 |
| A-38 | Q2 | secalign | 论文页（arXiv） | 机械探针 | 新增 | 引文列 |
| A-39 | Q2 | struq | 论文页（arXiv） | 机械探针 | 新增 | 引文列 |
| A-40 | Q2 | webinject | 论文页（arXiv） | 机械探针 | 新增 | 引文列 |
| A-41 | Q2 | ward | 论文页（arXiv） | 机械探针 | 新增 | 引文列 |
| A-42 | Q1 | owasp-genai | 标准页 | 机械探针 | 新增 | 引文列 |
| A-43 | Q1 | owasp-genai | 标准页 | 机械探针 | 新增 | 引文列 |
| A-44 | Q3 | dbt-labs | 官方仓库 | 机械探针 | 新增 | 引文列 |
| A-45 | Q3 | dbt-labs | 官方文档 | 机械探针 | 新增 | 引文列 |
| A-46 | Q3 | github-docs | 官方文档 | 机械探针 | 新增 | 引文列 |
| A-47 | Q1 | creativecommons | 标准页 | 机械探针 | 新增 | 引文列 |
| A-48 | Q1 | semver | 标准页 | 机械探针 | 新增 | 引文列 |
| A-49 | Q3 | kubernetes | 官方文档 | 机械探针 | 新增 | 引文列 |
| A-50 | Q2 | kalkbrener-packham | 论文页（arXiv） | 机械探针 | 新增 | 引文列 |
| A-51 | Q2 | algoxpert | 论文页（arXiv） | 机械探针 | 新增 | 引文列 |
| A-52 | Q2 | maier-paape-platen | 论文页（arXiv） | 机械探针 | 新增 | 引文列 |
| A-53 | Q1 | prisma | 官方声明页（标准组织） | 机械探针 | 新增 | 引文列 |
| A-54 | Q1 | cochrane | 官方手册章页 | 机械探针 | 新增 | 引文列 |
| A-55 | Q1 | cochrane | 官方手册章页 | 机械探针 | 新增 | 引文列 |
| A-56 | Q2 | bird-interact | 论文页（arXiv HTML） | 机械探针 | 新增 | 引文列 |
| A-57 | Q2 | beaver | 论文页（arXiv HTML） | 机械探针 | 新增 | 引文列 |
| A-58 | Q1 | odcs | 标准页 | 机械探针 | 新增 | 引文列 |
| A-59 | Q3 | openmetadata | 官方文档 | 机械探针 | 新增 | 引文列 |
| A-60 | Q2 | kqa-pro | 论文页（arXiv HTML） | 机械探针 | 新增 | 引文列 |
| A-61 | Q1 | w3c | 标准规范页（W3C TR） | 机械探针 | 新增 | 引文列 |
| A-62 | Q2 | factscore | 论文页（arXiv HTML） | 机械探针 | 新增 | 引文列 |

**交叉验证状态（X 轴聚合面见 [M7 §6](../../docs/M7_EVIDENCE_LOG.md)）**：38 条按独立性组聚合后，仅 2 个主张簇达 2 独立组——OpenMetadata（A-14 `openapps` + A-15 `openmetadata`）与 FIBO（A-16 `dawiso` + A-35 `fibo-github`），且均无 Q1 源 ⇒ 按 M10 门槛记「存量不达标」（存量不追溯）；A-09 / A-24 / A-36 同属 `fire` 组（论文版 / arXiv 版 / 官方仓——同一成果不同载体，组内互证**不计**独立源数）；其余断言均为单组单源。**P-032 新增组（2026-12-25）**：`owasp-genai` 组内 A-42 / A-43 两标准页互证不计独立；`secalign` 与 `struq` 虽分属两组，但作者群重叠（Sizhe Chen 均为一作、David Wagner 共同署名），跨组互证的独立性弱于载体表面分散度，如实登记；威胁模型主张簇（BS-05 盘点面）含 2 独立组且 **≥1 Q1**（A-42 / A-43 OWASP 标准页）+ 跨载体类型（arXiv 论文页 × OWASP 标准页）——若后续以该簇支撑阻断性断言，M10 各条件均已具备。**注**：适配层 §2 细则第 4 条的「`[单源-待二核]` 标注实测 0 处」指主表行内**标记字样**为零（grep 读数仍真）；本表按组聚合的**实际单源状态**为 51 条（A-62 与 A-29 同属 factscore 组（P-037 续轮未新增组）；P-037 新增 `bird-interact` / `beaver` / `kqa-pro` / `w3c` 四组各单源、`odcs` / `openmetadata` 复用既有组——A-58 与 A-04 ~ A-06 同组、A-59 与 A-14 / A-15 同组共源（查询分类与契约对齐主张簇未达 M10 双独立组门槛，仅作支撑性对标）；P-036 新增 `prisma`、`cochrane` 两组——A-53 PRISMA 官方声明页（Q1 标准组织页）单源、A-54 / A-55 同属 `cochrane` 组（官方手册 Ch.13 / Ch.15，同发布主体不同章）——两组均单源，证据综合层主张簇未达 M10 双独立组门槛，仅作支撑性对标、不作阻断性依据）（P-035 新增 `kalkbrener-packham` / `algoxpert` / `maier-paape-platen` 三组各单源 Q2；PIT 语义主张簇含 1 组 + Q2 载体，未达 M10 双独立组门槛，仅作支撑性对标、不作阻断性依据）（P-033 新增 A-44 / A-45 同属 `dbt-labs` 组——官方仓与官方文档两载体互证不计独立；P-034 新增 `github-docs` / `creativecommons` / `semver` / `kubernetes` 四组各单源，其中 A-47 / A-48 为 Q1 标准页——ShareAlike「继承源约束」主张与 SemVer「破坏性变更升 MAJOR」主张各含 1 组 + Q1 官方载体，未达 M10 双独立组门槛，仅作支撑性对标、不作阻断性依据）——两者口径不同，不冲突（标记属行内声明，聚合状态属本表登记）。

## 3. 调研发现

### 3.1 外部对标（七类可借鉴形态）

| 环节 | 首选对标 | 本方案要借的**具体机制** | 对应断言 |
|------|---------|---------------------|---------|
| Connector 协议 | ODCS | 契约以 YAML 表达（schema / quality / service level / version），金融域只加扩展位 | A-04 ~ A-06 |
| 消歧核心 | OpenRefine reconciliation | 候选生成与属性匹配改为标准服务调用；人工确认过的映射作为稳定引用保存 | A-07、A-08 |
| 学术线类目 | FIRE | 本地自拟类目与 13 类实体 / 18 类关系做映射表（DESIGN v1.6 已落地，P-012） | A-09、A-36 |
| 时点正确 | RelBench | 训练/验证/测试按时间固定切分，查询绑定 as_of | A-10、A-11 |
| 形式化门禁 | formal-mathfin | blueprint 组织 + 假设必须写全，可映射为 claim 的证明依赖链 | A-12、A-13 |
| 治理与 agent 访问 | OpenMetadata | catalog/lineage/quality/governance 合图 + MCP 受治理访问 | A-14、A-15 |
| 金融业务词汇 | FIBO | 用外部本体做上位对齐层，避免从零命名（DESIGN v1.6 已落地域级映射，P-012） | A-16、A-35、A-37 |

### 3.2 盲区扫描（BS-01 ~ BS-17，按严重度）

| 编号 | 盲区 | 严重度 | 影响面 | 建议处理 | 修订项 |
|------|------|-------|-------|---------|-------|
| BS-01 | 无 Point-in-Time 纪律与前视偏差门禁 | 严重 | 全库可信度 | 补 as-of 绑定、vintage 存储、G1-PIT 门禁 | V1.1-01 / V1.1-02 |
| BS-02 | 缺证据综合（元分析）层 | 严重 | 结论可信度 | 补 claim family、null result 一等公民、族级证据等级 | V1.1-03 |
| BS-03 | 缺查询分类，"市场侧断言必须有文献证据"过度约束 | 严重 | 高频场景可用性 | 按 Q1/Q2/Q3 三类查询裁剪覆盖度检查 | V1.1-04 |
| BS-04 | agent-facing 契约与检索语义缺失 | 高 | 落地形态 | 补四工具契约、调用顺序、引用格式、本体 verbalisation | V1.1-10 |
| BS-05 | 无威胁模型（提示注入 / 数据外泄） | 高 | 合规与安全 | 补内容信任分级、片段级脱敏、抽取产物禁入指令通道 | V1.1-11 |
| BS-06 | 无抽取质量漂移监控 | 中高 | 长期可用性 | 指标按语料切片分层，发布逐切片比对 | V1.1-12 |
| BS-07 | 公司行动与指数成分变更缺事件建模 | 中高 | 市场实体线 / PIT | 补 `corporate_action` / `constituent_change`，announcement 与 effective 分离 | V1.1-08 |
| BS-08 | 缺 claim 级归并阶段（伪冲突风险） | 中 | 冲突准确率 | 管线改为 归并 → 冲突检测 → 消解 | V1.1-07 |
| BS-09 | 本体领域覆盖度不可度量 | 中 | 本体完备性 | 补覆盖度矩阵，发布门禁纳入 | V1.1-05 |
| BS-10 | 无成本与吞吐模型 | 中 | 交付可行性 | 补分级模型路由表 + 每阶段调用量/墙钟估算 | V1.1-18 |
| BS-11 | 自研 Connector 协议 vs 现成 ODCS | 中 | 互操作与工作量 | 改为 ODCS 为准 + 金融域扩展位 | V1.1-06 |
| BS-12 | 口径缺可执行表达式语言与求值语义 | 中 | "可复算"落地 | 补口径表达式 DSL + 求值语义 + 基准算例 | V1.1-09 |
| BS-13 | 无 CI / 测试策略与 tests/ 布局 | 中低 | 工程可维护 | 补 tests/ 布局 + CI 门禁 | V1.1-14 |
| BS-14 | 衍生知识的再分发与 IP 边界缺失 | 中低 | 商业化 | 补 publish_rights 维度与内外发布可见性 | V1.1-15 |
| BS-15 | 同名异义词表缺发现机制 | 低 | 消歧长期效果 | 反馈闭环反哺别名/消歧词表 | V1.1-16 |
| BS-16 | 缺对外发布的消费者契约 | 低 | 集成方体验 | 补 API 版本解耦与弃用政策 | V1.1-17 |
| BS-17 | 金融类目未与外部金融本体对齐 | 中 | 互操作与命名一致性 | 改为「外部对齐层 + 本地扩展层」双层结构 | V1.1-05 |

**扫描方式与语气声明**（E4）：本表为**盲区扫描结果，发现 17 项**，扫描范围为设计文档 v1.0 全 10 章 + 附录，逐章找反例；非抽样。

### 3.3 设计决策的外部支持锚点（DA-1 ~ DA-8）

> 编号前缀 `DA-` = Decision Anchor，与 [DESIGN.md](./DESIGN.md) §0.2 的 `D1–D11`（关键设计决策）**不重号**。
> **覆盖补全（P-034 后支撑审计轮，2026-12-26）**：本表原建表时只覆盖 D1–D8（v1.0 时代决策）；v1.1 新增的 D9–D11（BS-01/02/03 严重盲区修复）此前无支撑状态登记——本轮支撑审计检出（R-C 同形：设计推进而支撑登记面未同步）并补行，支撑强度如实标注（不为补而强标）。

| 锚点 | 对应设计决策 | 支撑强度 | 依赖的 A 级证据 |
|------|------------|---------|--------------|
| DA-1 | D1 六问本体模型 | 强（但有边界） | A-01、A-02 |
| DA-2 | D2 claim 一等公民 + 冲突网络 | **中**（P-011 取证轮锚点闭合：冲突检测 A-22 / A-23 + 引文评测 A-28 / A-29） | A-22、A-23、A-28、A-29 |
| DA-3 | D3 口径独立建模 | **中**（P-033 调研轮 2026-12-25 取证：dbt Semantic Layer / MetricFlow 官方载体原文级直取 A-44 / A-45——指标契约以代码与表达式字段承载（agg / expr / filter），name / label / description（概念）与 type + 口径字段（计算定义）结构分离，与 concept / metric_spec 分离同构；BQL 商业闭源侧官方载体不可公开直取，未证实、不引） | A-44 / A-45 |
| DA-4 | D4 双时间模型 | 中→强 | A-10、A-11 |
| DA-5 | D5 质量门禁前置 | 强 | A-04、A-06、A-14 |
| DA-6 | D6 形式化门禁分级 | 强 | A-12、A-13 |
| DA-7 | D7 冲突不静默消解 | 中 | A-07、A-08 |
| DA-8 | D8 口径/映射可追到字段级 | 强 | A-14 |
| DA-9 | D9 Point-in-Time 纪律 | **中**（P-035 调研轮 2026-12-26 取证：A-50 Kalkbrener & Packham 以马尔可夫框架正式化 PIT / TTC 评级哲学并在 Merton 型过程上演示构造——金融域 PIT 语义的直接正式化锚点；A-51 WFA purge gaps 信息泄漏协议 + A-52 回测不可决情形显式处理——回测时点纪律的协议化先例；金融数据基础设施方法论（Moody's / CRSP / IMF）官方载体不可公开直取，未证实、不引） | A-50 / A-51 / A-52 |
| DA-10 | D10 证据综合层（claim family / null result / 族级证据等级） | **中**（P-036 调研轮 2026-12-26 取证：A-53 PRISMA 2020 声明官方页——系统综述 / meta 分析的结构化报告规范（statement paper + checklist + abstract checklist + 模板流程图），证据综合过程清单化可核查的标准承载；A-54 Cochrane 手册 13 章——非发表偏倚权威定义（报告决策受 P 值 / 效应量 / 方向影响）+ funnel plot 检验的适用边界与制度替代，null result「已检验 ≠ 未报告」区分的方法学依据；A-55 Cochrane 手册 15 章——GRADE 证据确信度分级（结论措辞由效应估计 × 确信度共同决定、多域共定不确定性），族级证据等级的直接方法学对标；PROSPERO 预注册平台与 GRADE 工作组官网官方载体不可静态直取，未证实、不引） | A-53 / A-54 / A-55 |
| DA-11 | D11 查询三分类裁剪覆盖度 | **中**（P-037 调研轮 2026-12-27 取证：A-60 KQA Pro 以显式问题类型（QueryName / SelectBetween 等）+ KoPL 组合函数族建模 KB 问答——Q1 纯数据查询与事实获取族函数同构；**qualifier knowledge（限定词三元组——((实体, 谓词, 值), point in time, 时点) 键值对限定）与 Q2 口径维度同构**——时点 / 单位 / 条件限定显式化为限定词键值，正是 metric_spec 口径分离的查询面镜像；Q3 证据综合结论无外部 KGQA 基准对应（KQA Pro 单事实 / 计算推理不覆盖多源证据综合与族级结论）——治理扩展增值面而非缺口，显式自证） | A-60 |

### 3.4 无外部锚点支撑、须自证的决策（C 类判断）

| 编号 | 等级 | 判断 | rationale | 依赖的假设声明 |
|------|------|------|-----------|--------------|
| C-1 | 【C】 | **claim 一等公民 + 冲突网络**应保留为核心知识单元 | 实证结论会被后续研究证伪与修正，覆盖式更新会静默丢失争议；该主张的外部锚点（FActScore / ALCE / WikiContradiction / ContraDoc）已于 P-011 取证轮取得 A 级证据（A-29 / A-28 / A-22 / A-23）——但「应保留为核心知识单元」仍是设计取舍而非事实断言，故维持判断登记，引用面已闭合 | 假设：文献抽取确有必要保留冲突态（原 H-12 查证需求已由 A-28 / A-29 闭合） |
| C-2 | 【C】 | **口径独立建模**（concept 与 metric_spec 分离）应保留 | 同一"波动率"存在多种计算口径，不分离则无法回答"用的是哪个口径"；dbt 侧已由 **P-033 调研轮（2026-12-25）取证**（A-44 MetricFlow README「Build and maintain all of your metric logic in code」+ A-45 dbt 指标契约属性参考——expr / agg / filter 等表达式字段承载口径、概念与口径结构分离）；BQL 商业侧官方载体不可公开直取（主站 bot-wall / 文档需 Terminal 授权），未证实、不引 | 原假设「商业指标定义确以表达式而非散文承载」**在开源工业实践侧已证实**（dbt / MetricFlow）；BQL 商业侧待其载体可公开访问时补证（未直取项登记于 M7 样本 33） |
| C-3 | 【C】 | DESIGN §3.3 canonical **六类记录**的划分为自拟，需补逐字段对齐 | **P-037 调研轮（2026-12-27）已补字段级对齐**：ODCS 契约字段级示例（A-58——name / domain / dataProduct / description / purpose / limitations / usage）与 OpenMetadata 实体面（A-59——700+ JSON Schemas：Tables / Glossaries / Tags / Classifications / Data Products / Domains）直取后逐类映射：Document / Table / EntityRecord 可与外部契约字段级对齐，Chunk / Series / ProvenanceRecord 为本仓扩展形态（外部标准无对应实体） | 假设：canonical 层可独立于数据源契约表达；查证路径见附录 C 的 H-13 |
| C-4 | 【C】 | DESIGN §4.6 **十维标签体系**中仅 T1 主题树有本地资产支撑，其余九维为自拟 | **P-037 调研轮（2026-12-27）查证**：T2 SKOS 概念维度获标准锚点（A-61）；T4 资产类别（GICS）/ T7 地域（ISO 3166）/ T8 语言（ISO 639）标准存在但官方载体不可静态直取（登记未直取）；T3 方法族 / T5 证据等级 / T6 时效 / T9 实体类型 / T10 合规经查证无公开标注标准可对标，维持自拟自证 | 假设：九维分类可由本体系的治理需求推导；查证路径见附录 C 的 H-14 |
| C-5 | 【C】 | DESIGN §8.1 的**全部阈值**（0.90 / 0.95 / 0.85 / 98% 等）应视为设计建议值，须由 gold set 校准后固化 | 无外部基准；ALCE / FActScore 的指标定义已取得 A 级证据（A-28 / A-29），但阈值校准须 gold set 实测（交付形态受限） | 假设：gold set 可构造出足以校准阈值的样本量；查证路径见附录 C 的 H-07 |
| C-6 | 【C】 | DESIGN §6.7 **威胁模型**（内容信任分级、片段级脱敏、抽取产物禁入指令通道）应补 | 原判据「本条无开源锚点」已由 **P-032 调研轮（2026-12-25）闭合**：攻防族原文锚点 A-38（SecAlign）/ A-39（StruQ）/ A-40（WebInject）/ A-41（WARD）+ 标准锚点 A-42（OWASP LLM01 提示注入定义）/ A-43（OWASP LLM02 敏感信息披露）——「不可信内容作数据、指令与数据通道分离」获 StruQ 双通道设计直接对标（A-39），信任分级与「不可信内容作数据处理」纪律获 LLM01 定义支撑（A-42），片段级脱敏与外泄防护获 LLM02 支撑（A-43）；原「查证路径见附录 C 的 H-02」为跨节错位引用（附录 C 的 H2 条目实为 BIRD-Interact 榜单假设，与威胁模型无关），本轮现状盘点检出并改指 A-38 ~ A-43——计入 M7 样本 32 形态 II（映射闭合 ×1） | 原假设「抽取流程确实存在提示注入攻击面」**已由取证证实**（LLM01 标准定义 + 攻防四篇的系统性威胁建模） |

---

## 4. 综合分析

### 4.1 关键发现总结

1. **骨架站得住**。三线合一本体、claim 一等公民、口径独立建模、四条版本线、六道门禁互相自洽，与本机三个仓库的真实资产咬合（A-17 ~ A-21），没有"凭空画饼"的部分。
2. **但它是一份"图谱中心"的方案，还不是一份"投研中心"的方案**——这是本轮最核心的判断，三项严重盲区（BS-01 / BS-02 / BS-03）都指向同一件事：缺"时间"与"证据"两根柱子。
3. **三处自研应换成现成标准**：数据契约用 ODCS、消歧核心用 reconciliation 模式、类目体系与外部金融本体对齐（A-04 ~ A-09）。
4. **本机复用被低估**：`%PAPER_ROOT%\paper_cli\` 是可运行实现（A-17），`%TEXTBOOK_ROOT%` 的四件套（门禁 / 判决 / 图校验 / 台账）是可直接迁移的治理范式（A-19），`%SEMANTICA_ROOT%` 的 competency question 评测器正是"六问完备性检查"的现成底座（A-20）。

### 4.2 调研结论 → 设计决策映射

| 调研结论 | 落入设计的哪一处 |
|---------|----------------|
| BS-01 / BS-07 | DESIGN §3.8 Point-in-Time 纪律；门禁 G1-PIT |
| BS-02 | DESIGN §2.7 证据综合层（claim family / null result / 族级证据等级） |
| BS-03 | DESIGN §8.5 覆盖度门禁按 Q1/Q2/Q3 裁剪 |
| BS-04 | DESIGN §9.8 Agent 消费契约 |
| BS-05 | DESIGN §6.7 对抗与威胁模型 |
| BS-11 | DESIGN §3.2 Connector 协议（ODCS 为准 + 金融域扩展） |
| BS-08 | DESIGN §5.3~§5.6（归并 → 族归集 → 冲突检测 → 消解） |
| BS-12 | DESIGN §2.8 口径表达式 DSL 与求值语义 |
| BS-09 / BS-17 | DESIGN §2.6 外部对齐层（FIBO / FIRE）+ 本地扩展层 |
| 结论 4 | DESIGN §9.1 复用矩阵（本地资产按"可运行实现"重估） |
| BS-10 | DESIGN §9.3 路由与成本模型表；§9.5 排期修正表 |
| BS-13 | DESIGN §7.2 tests/ 布局；§8.7.1 CI 门禁（外部锚点 A-46） |
| BS-14 | DESIGN §3.1 registry `publish_rights` 字段；§3.4 发布权利表（外部锚点 A-47） |
| BS-15 | DESIGN §6.5 词表反哺回路 |
| BS-16 | DESIGN §7.2 消费者契约（外部锚点 A-48 / A-49） |

### 4.3 修订清单（V1.1-01 ~ V1.1-21）

| 编号 | 目标章节 | 修订内容 | 严重度 | 工作量 |
|------|---------|---------|-------|-------|
| V1.1-01 | 新增 §3.8 | Point-in-Time 纪律章：as-of 绑定、vintage vs 修订值、宏观可知性语义 | 高 | 中 |
| V1.1-02 | §8.7 | 新增门禁 G1-PIT | 高 | 小 |
| V1.1-03 | 新增 §2.7 | 证据综合层 | 高 | 大 |
| V1.1-04 | §8.5 + §1.3 | 引入 Q1/Q2/Q3 三分类查询 | 高 | 中 |
| V1.1-05 | §2.2 / §2.3 | 类目与关系改为外部对齐层 + 本地扩展层，附映射表 | 中 | 中 |
| V1.1-06 | §3.2 | Connector 协议改为 ODCS 为准 + 金融域扩展位 | 中 | 中 |
| V1.1-07 | §5 | 顺序改为归并 → 冲突检测 → 消解 | 中 | 小 |
| V1.1-08 | §2.2 | 新增 corporate_action / constituent_change；asset 属性改区间有效 | 中 | 中 |
| V1.1-09 | §2.2 / §8.4 | 口径表达式 DSL + 求值语义 + 基准算例 | 中 | 大 |
| V1.1-10 | 新增 §9.8 | Agent 消费契约 | 高 | 中 |
| V1.1-11 | 新增 §6.7 | 对抗与威胁模型 | 高 | 中 |
| V1.1-12 | §8.1 / §8.2 / §8.9 | 质量指标按语料切片分层 | 中 | 中 |
| V1.1-13 | §8.8 | 看板增加"最差切片"视图 | 低 | 小 |
| V1.1-14 | §7.2 | 布局补 tests/；补 CI 门禁 | 中低 | 小 |
| V1.1-15 | §3.4 | source registry 增加 publish_rights | 中低 | 小 |
| V1.1-16 | §6.5 | 反馈闭环反哺别名与消歧词表 | 低 | 小 |
| V1.1-17 | §7.2 | 增加消费者契约 | 低 | 小 |
| V1.1-18 | §9.3 / §9.5 | 分级模型路由表 + 调用量/墙钟估算 | 中 | 小 |
| V1.1-19 | §9.1 | 本地可运行实现与本体评测底座按"可直接调用"重估 | 低 | 小 |
| V1.1-20 | §8.1 / §4.2 / §3.1 | 阈值与版本号加"设计建议值 / 待复核"标注；补外部基准引用 | 低 | 小 |
| V1.1-21 | §2.6 | Apache Ossie 补 incubating 状态与转换器细节 | 低 | 极小 |

> **本轮状态**：V1.1-01 ~ V1.1-21 已在 [DESIGN.md](./DESIGN.md) v1.1 ~ v1.3 中全部落实；逐条变更与核验结果见 DESIGN §10.1 与 §10.3。

---

## 5. 结论

1. **保留骨架**。六问映射、三线合一、claim 一等公民、四条版本线、六道门禁均与本机资产一一对应（A-17 ~ A-21），不推翻重写。
2. **补"时间"与"证据"两根柱子**（BS-01 / BS-02），并解除对高频数据查询的过度约束（BS-03）——这三项决定这套体系能否用于投研，而不只是"知识展示"。
3. **三处自研换现成标准**（ODCS / reconciliation / 外部金融本体对齐），直接砍工作量并换互操作。
4. **诚实边界**：经 P-011 取证轮，外部 A 级锚点达 30 条（T1 29 + T2 1）；P-012 轮增 A-36 / A-37、P-032 ~ P-037 六轮（2026-12-25 ~ 27）增 A-38 ~ A-62 后，现为 **57 条外部 A 级**（T1 56 + T2 1），全部原文级可 grep 且经机械逐字复验；假设区收缩至 2 条（H-3 不可判定 / H-7 待查证；P-037 轮 H2 / H13 / H14 升级或闭合退出），均含查证路径，**不得作为论据使用**。未取证的外部表述（如 BQL / dbt 指标契约）仍只出现在 C 类判断的 rationale 中，不作论据。

---

## 附录 A：引用来源清单（DC3 分档）

| 档 | 含义 | 本仓用法 |
|----|------|---------|
| 1 | 仓库内有效（原样相对链接） | 仓内文档互链，一律可解析 |
| 2 | 源项目可解析 `[源项目·<path>]` | 指向 `%SPEC_WORKFLOW_ROOT%` 的规范文件 |
| 3 | 真悬空 `[外部·未随迁]` | 本仓**无**此类引用 |
| 4 | 本地工具 `[本地工具·仓库外]` | 本机外部仓（`%PAPER_ROOT%` / `%TEXTBOOK_ROOT%` / `%SEMANTICA_ROOT%`）一律以**行内代码**承载，不写相对链接 |

**本文件引用的上游规范**（档 2）：

- [源项目·SPEC_PROCESS.md](%SPEC_WORKFLOW_ROOT%/SPEC_PROCESS.md)
- [源项目·spec/doc-contract/PLAN.md](%SPEC_WORKFLOW_ROOT%/spec/doc-contract/PLAN.md)
- [源项目·docs/ASSERTION_EVIDENCE_FRAMEWORK.md](%SPEC_WORKFLOW_ROOT%/docs/ASSERTION_EVIDENCE_FRAMEWORK.md)
- [源项目·docs/DECISION_RECORD_CONTRACT.md](%SPEC_WORKFLOW_ROOT%/docs/DECISION_RECORD_CONTRACT.md)

## 附录 B：B 类推断登记（机读）

> 承上游 AEF 附录 B 形态。`dc_validator` M4 按 `"id": "B#"` 重数，**每条只登记一次**。
> 每条含：显式推理链 + 各依赖源的 A 级证据编号。

```json
[
  {"id": "B1", "assertion": "六问可作为本体系的顶层语义框架，但不等价于覆盖全部知识语义",
   "chain": ["六问是语义契约而非静态 schema (A-01)", "认证与回答分属两阶段 (A-02)", "可答性检查经 MCP 暴露 (A-03)", "FIBO 负责业务词汇而非知识语义 (A-16)"],
   "deps": ["A-01", "A-02", "A-03", "A-16"], "confidence": 0.9},
  {"id": "B2", "assertion": "自研 Connector 协议应替换为 ODCS，金融域仅保留扩展位",
   "chain": ["ODCS 已是机器可读、可版本控制的契约标准 (A-04)", "契约以 YAML 承载，可像代码评审 (A-05)", "SLA 与行为约束同属契约 (A-06)", "本体系 §7.1 的快照版本与契约版本同构"],
   "deps": ["A-04", "A-05", "A-06"], "confidence": 0.9},
  {"id": "B3", "assertion": "消歧核心机制应改为标准 reconciliation 服务调用，而非自建打分流水线",
   "chain": ["reconciliation 即与外部源匹配的过程 (A-07)", "其子任务已含实体解析/字段匹配/重复检测 (A-08)", "本体系 §5.2 的候选生成与属性匹配正对应这两项", "人工确认映射稳定保存与 §6.3 人工编辑持久保留同构"],
   "deps": ["A-07", "A-08"], "confidence": 0.9},
  {"id": "B4", "assertion": "学术概念线的类目与关系应与 FIRE 的分类法做映射表，而非从零自拟",
   "chain": ["FIRE 给出 13 类实体与 18 类关系 (A-09)", "本体系 §2.2 自拟了 9 类学术节点", "映射表可机械核验遗漏"],
   "deps": ["A-09"], "confidence": 0.9},
  {"id": "B5", "assertion": "时点正确性门禁应采用固定时间切分语义，并把查询绑定到 as_of",
   "chain": ["RelBench 使用固定时间切分 (A-10)", "v2 扩展为大规模仓库 (A-11)", "双时间模型是必要非充分条件", "本体系须叠加 vintage 概念才闭环"],
   "deps": ["A-10", "A-11"], "confidence": 0.9},
  {"id": "B6", "assertion": "形式化门禁 Tier A 有现成底座可照搬，Tier C 可采用证明与实现对拍范式",
   "chain": ["formal-mathfin 已覆盖随机分析/无套利/衍生品定价 (A-12)", "以 blueprint 组织且假设必须写全 (A-13)", "无套利性质族是 Tier A 的天然命题族", "blueprint 可映射为 claim 的证明依赖链"],
   "deps": ["A-12", "A-13"], "confidence": 0.9},
  {"id": "B7", "assertion": "治理面与 agent 访问面可合为一个受治理的图，而非两个分离系统",
   "chain": ["OpenMetadata 合图并提供 MCP (A-14)", "官方把 MCP 定义为 agent 查询元数据图的标准方式 (A-15)", "本体系 §8.6 认证工作台与 §9.3 agent 面当前分离"],
   "deps": ["A-14", "A-15"], "confidence": 0.9},
  {"id": "B8", "assertion": "金融业务词汇应对齐外部金融本体而非从零命名，但 FIBO 不覆盖研究方法与实证结论",
   "chain": ["FIBO 以 OWL 构建、按季度正式发布 (A-35)；T2 术语表另称以 RDF 格式发布并含词汇表与数据字典 (A-16，其 RDF 表述未经官方原文证实)", "FIBO 属业务本体，不覆盖研究线", "故应为外部对齐层 + 本地扩展层双层结构"],
   "deps": ["A-16", "A-35"], "confidence": 0.75},
  {"id": "B9", "assertion": "本机三仓存在可直接调用的实现底座，复用矩阵不应只按参考设计计入",
   "chain": ["paper_cli 为可运行实现 45 源文件（排除 __pycache__ 字节码）(A-17)", "pilot_distill 提供 NLI 等价性实现 (A-18)", "Textbook 提供门禁/判决/校验/台账四件套 (A-19)", "semantica 提供本体评测底座 (A-20)", "因此 §9.1 的复用矩阵须重估"],
   "deps": ["A-17", "A-18", "A-19", "A-20"], "confidence": 0.9},
  {"id": "B10", "assertion": "本仓已具备声称 FIBO/FIRE 对齐能力的论据（类目映射表已落地，机械可核验）",
   "chain": ["本机无 ontology_models/FIBO (A-21) —— 本仓不复制上游全文，仅作映射（ADR-0003 边界）；FIBO 官方仓库原文已取得 A 级证据 (A-35)；类目映射表已落地：DESIGN §2.2 FIBO 域级 25 类目 (M-01~M-25) + FIRE 类型级 13 实体/18 关系 (E-01~E-13 / X-01~X-18)，机械核验协议四检查 4/4 PASS (2026-12-25)", "故对齐工作为既成事实，持续受 DESIGN §7.2 版本同步与 §2.2 映射纪律约束"],
   "deps": ["A-21", "A-35"], "confidence": 0.9}
]
```

## 附录 C：假设区

> **无证据断言，禁止进入正文结论**。每条含查证路径。`dc_validator` M4 按 `[H#]` 重数，**每条只出现一次**。
> **P-011 取证轮（2026-12-24）处置记录**：原 16 条中 **11 条已升级或闭合**——H-1（ContrAD 三通道检索不可得，按登记备选路径换锚为 A-22 / A-23）、H-4（→ A-31）、H-5（原版本假设证伪，按现行实值登记为 A-32）、H-6（三个旧限流值证伪，按现行实值登记为 A-33）、H-8（→ A-34）、H-9（→ A-24）、H-10（→ A-25 / A-26；「2.8k 财报」数字未证实、不升级）、H-11（→ A-27）、H-12（→ A-28 / A-29）、H-15（「leakage-safe」证伪，按实际表述登记为 A-30）、H-16（→ A-35）。下表为**剩余 5 条**，均含细化后的查证路径。

> **状态列（P-027 落地，2026-12-25）**：封闭三态词表 = `待查证` / `不可判定` / `已证伪`——「不可判定」（L0/L1 判否：无外生锚或载体不可回溯）与「已证伪」（已拿到证据且查为假）自此与「待查证」在登记面上**分列**，修复「不可判定与已证伪同形」盲区（F2K-DIS-019 / 适配层 §3.1）。现存 2 条（H3 不可判定、H7 待查证）。**P-037 处置记录（2026-12-27）**：**H2 已升级**——名次 / 成绩引文取论文结果表述（A-56 Bird-Interact UNA 基线 32.6% vs 函数驱动 87.3–97.3%、A-57 BEAVER SOTA 10.8% / oracle 30.1%），不再依赖 JS 渲染的在线榜单；**H13 已闭合**——ODCS 契约字段级示例（A-58）与 OpenMetadata 实体面（A-59）直取后逐类映射：Document / Table / EntityRecord 可与外部契约字段级对齐（Document ↔ ODCS 契约描述段、Table ↔ ODCS schema 段 / OMD Table、EntityRecord ↔ OMD Glossary Term / Tag），Chunk / Series / ProvenanceRecord 为本仓扩展形态（外部标准无对应实体）；**H14 已闭合**——T2 SKOS 概念维度获标准锚点（A-61），T4 GICS / T7 ISO 3166 / T8 ISO 639 标准存在但官方载体不可静态直取（按 NIST 先例登记未直取项），T3 方法族 / T5 证据等级（文献类型面）/ T6 时效 / T9 实体类型 / T10 合规经查证无公开标注标准可对标、维持自拟自证；**H3 维持待查证**——arXiv API 精确短语查询 0 命中（2026-12-27 复查）、Semantic Scholar API 持续 429 限流、ACL Anthology 搜索页为 Google CSE JS 渲染不可静态读取，三通道仅一通道完成。**P-037 续轮处置（2026-12-27）**：H3 复查补 Crossref / OpenAlex 两通道（均 0 结果）后转「不可判定」；H7 补外部实测值域对照 A-62 后维持待查证（gold set 校准仍挂 P-014 实施期）。
> **P-037 登记注记（2026-12-27）**：H2 / H3 / H13 / H14 四条查证已并入 P-037 假设区清剿 + DA-11 自证合并轮（用户裁决 2026-12-27，源自总纲调研覆盖分析轮）；H7 维持挂 P-014（gold set 校准属实施期动作）。查证结果按状态三态词表（待查证 / 不可判定 / 已证伪）分列或升级 A 级。

| 编号 | 状态 | 假设 | 为何未达 A 级 | 查证路径 |
|------|------|------|-------------|---------|
| [H3] | 不可判定 | KGsEval 是本体评测的现成项目 | P-037 续轮（2026-12-27）四通道零命中：arXiv 精确短语（两轮）、Crossref（bibliographic 与 title 双查询）、OpenAlex 均 0 结果；DBLP 为 Anubis bot-wall、Semantic Scholar API 持续 429、ACL Anthology 结果区 Google CSE JS——六通道四成零命中、二不可静态读取；历史评审报告（设计评审报告_盲区扫描与外部锚点.md）自证「检索未命中该确切项目名；改用 KGEval」——系历史转述失真（疑为 KGEval 误记），无外生锚、不能机械证伪全网不存在 | 正文断言面无以该名为论据的引用（假设区本禁作论据）；若未来任一权威库命中，按状态三态词表回转「待查证」并升级取证 |
| [H7] | 待查证 | §8.1 全部阈值（0.90 / 0.95 / 0.85 / 98%）可作为发布门禁线 | 无外部基准，属设计建议值；P-037 续轮（2026-12-27）补外部实测值域对照 A-62——开放生成类事实性指标 SOTA 级实测仅 71.5%（PerplexityAI，直接复制正确维基页面），与本仓结构化抽取门禁不同任务面、不可直接对照——阈值的最终校准仍须 gold set 实测（交付形态受限，P-014 解锁前不可执行） | 用 gold set 校准（挂 P-014）；指标口径可参照 A-28 / A-29 的官方定义；生成类指标不可替代本校准（A-62 实测对照证明任务面差异） |
