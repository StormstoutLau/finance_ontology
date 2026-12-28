# 实施文档：金融投研领域知识工程体系

---

id: finance2kg-knowledge-engineering-IMPLEMENTATION
type: design
version: 1.17
status: verified
date: 2026-12-25
depends: [finance2kg-knowledge-engineering-DESIGN, finance2kg-knowledge-engineering-RESEARCH]
upstream: null
---

> **Feature**：finance2kg-knowledge-engineering
> **创建日期**：2026-12-23
> **状态**：verified（实施规格已定稿）
> **Spec 步骤**：Step 5–6（实施 → 实施 Review）
> **基于设计**: [DESIGN.md](./DESIGN.md) v1.19
> **基于调研**: [RESEARCH.md](./RESEARCH.md) v1.14
> **交付形态**：**仅设计文档**——本文件是**实施规格与契约**，不是实施实录；文中一切"实现"均指"实现已设计定稿"，**本仓不含任何可运行代码**（边界见 [ADR-0003](../../adr/ADR-0003-design-only-delivery-boundary.md)）。

---

## 0. 诚实边界（先声明再下结论）

| 边界 | 内容 |
|------|------|
| 无可运行实现 | 本仓零代码、零数据样本、零模型产物。Phase 0–7 的"产出"均为**设计交付物**（schema、契约、规则、门禁定义）。 |
| 专业数据源未实跑 | Wind / iFinD / Choice 等只定义接口契约（DESIGN §3.2），**未实跑、未取得授权**。 |
| 阈值未校准 | DESIGN §8.1 全部阈值为**设计建议值**，须由 gold set 校准（RESEARCH 附录 C [H7]——gold set v1 校准挂实施期 M-2 里程碑）。 |
| 外部锚点取证等级偏低 | 外部 A 级 57 条（T1 56 + T2 1）已原文级取证并经 curl + grep 机械逐字复验；假设区仅余 2 条结构性留白（H3 不可判定 / H7 实施期校准）。 |

## 1. 实施概述

本体系的实施被拆为**8 个阶段（Phase 0–7）**，与 DESIGN §9.5 的路线一致，但在此明确每阶段的**产出物类型**与**退出标准**。每阶段的产出物一律为文档类制品（schema / 契约 / 规则 / 门禁 / 回归集规格），不含代码。

## 2. 工程细节

### 2.1 技术栈（**选型设计**，非已安装环境）

| 组件 | 技术 | 版本约束 | 验证状态 |
|------|------|---------|---------|
| 存储 | PostgreSQL + pgvector | 17 系 | 设计建议值，未部署 |
| 图存储 | FalkorDB | — | 设计建议值，未部署 |
| 服务层 | FastAPI + MCP | — | 设计建议值，未部署 |
| 日志 | structlog | — | 设计建议值，未部署 |
| 属性测试 | Hypothesis | — | 设计建议值，未部署 |
| 形式化 | Lean4 | 承 `%TEXTBOOK_ROOT%` 工具链 | 本机工具链存在 |
| 嵌入模型 | BGE-M3 | 维度 1024（**已复核**（RESEARCH A-34 模型卡：维度 1024）） | 未下载 |
| 抽取模型 | 本地 qwen2.5-7b 主力 + 远程大模型（仅 public 数据） | — | 未部署 |

### 2.2 依赖版本验证状态

| 依赖 | 声明版本 | 当前可核验状态 | 验证方式 |
|------|---------|--------------|---------|
| Marker / PaddleOCR | 沿用本地选型 | **已复核**（RESEARCH A-32：marker 2.1.5 / paddleocr 3.8.0 现行版本） | 官方 release 页 |
| arXiv / CrossRef / OpenAlex 限流 | 沿用本地历史约定 | **已复核**（RESEARCH A-33：四源现行限流已取证） | 各源官方 etiquette 页 |
| ODCS 契约版本 | v3.2.0 | **已核实原文**（RESEARCH A-04） | bitol.io 一手页面 |
| OpenMetadata 契约面 | 1.8 引入 MCP server | **已核实原文**（RESEARCH A-14/A-15） | 官方发布页 |

### 2.3 证据与来源治理三轴的实施位相（P-026 / P-027 回写，v1.6）

Q / X / 材料处理轴的**登记面与门禁定义已落地**（设计承载见 [DESIGN §3.9](./DESIGN.md)；生效词表见 [适配层](../../docs/ASSERTION_EVIDENCE_FRAMEWORK.md)，逐条登记见 [RESEARCH §2.5](./RESEARCH.md)，聚合面与 M10 / M11 定义见 [M7 §6 / §7](../../docs/M7_EVIDENCE_LOG.md)）；**机械执行属 Step 9 实现期**（P-014 blocked——[ADR-0003](../../adr/ADR-0003-design-only-delivery-boundary.md) 交付边界 + DEC-026 路线总纲定位，本仓不实现任何清洗 / 抽取 / 判别代码）。

### 2.4 目标文件结构（设计）

```
knowledge_base/
├── ontology/            本体（三线合一 + 外部对齐层）
├── connectors/          数据源连接器（ODCS + x-finance.* 扩展）
├── extraction/          抽取与打标（契约、规则、质量指标）
├── fusion/              归并 → 族归集 → 冲突检测 → 消解
├── evidence/            证据综合层（family、effect、null_result）
├── metric_spec/         口径表达式 DSL 与求值语义
├── versioning/          四条版本线 + manifest
├── quality/             七维指标 + 逐切片评测 + 门禁
├── serving/             Agent 消费契约（四工具 + 引用格式）
├── tests/               单测 / 契约测试 / gold set 回放 / 口径基准算例回归
└── docs/                契约文档与门禁说明
```

## 3. 分阶段实施计划

| Phase | 目标 | 产出物 | 退出标准 |
|-------|------|-------|---------|
| 0 | 语料与资产盘点 | 资产清单 + 许可与敏感度矩阵 | 每件资产有归属、许可、可用范围 |
| 1 | 骨架与本体 | 本体 schema（外部对齐层 + 本地扩展层）+ ID 规范 | 六问映射表齐备；ID 稳定性规则可机械检查 |
| 2 | 数据源接入 | Connector 契约（ODCS + 扩展位）+ registry | 契约文件可被 ODCS 工具校验通过 |
| 3 | 抽取与打标 | 抽取契约 + 打标规则 + 质量指标（含切片维度） | 抽取契约含证据定位与原子化要求 |
| 4 | 消歧与融合 | 归并/族归集/冲突/消解规则 + reconciliation 接口 | 伪冲突用例可被回归复现 |
| 5 | 更新迭代 | 触发源矩阵 + 增量管线 + 影响分析 | 影响分析可产出"受影响事实"清单 |
| 6 | 质量与门禁 | 七维指标 + 六层评测集 + 七道门禁 + CI 规格 | 每道门禁有可执行判据 |
| 7 | 消费端与工作台 | Agent 契约四工具 + 引用格式 + 看板规格 | 回答必带 claim/口径/证据/时效/置信 |

## 4. 接口定义（契约级）

### 4.1 Connector 契约（ODCS 为准 + 金融域扩展）

契约以 **YAML** 表达（ODCS 原生形态），金融域只加扩展位：

| 扩展位 | 含义 | 必填 |
|-------|------|------|
| `x-finance.adjustment` | 复权方式（none / back / forward） | 行情类必填 |
| `x-finance.calendar` | 交易日历口径 | 行情类必填 |
| `x-finance.vintage` | 初值 / 修订值标识与可得时点 | 宏观与财务序列必填 |
| `x-finance.license` | 许可与再分发权 | 全部必填 |
| `x-finance.sensitivity` | 敏感度分级（片段级） | 全部必填 |

### 4.2 Agent 工具四件套

调用顺序固定：`resolve_concept` →（Q1/Q2 时）`resolve_metric_spec` → **覆盖度检查** → `retrieve_evidence` → `assemble_answer`。**覆盖度检查不可跳过**，跳过即非法调用。

### 4.3 口径表达式 DSL

类型化、单位、算子、窗口函数、缺失值策略 + 八条求值语义（缺值、零方差、极值顺序、复权与收益先后等），每个口径必须附**基准算例**（输入 + 期望输出）供回归比对。基准算例的落地是 [PROGRESS](../../docs/PROGRESS.md) 的 P-013。

## 5. 门禁与流水线耦合

| 层 | 门禁 | 触发点 |
|----|------|--------|
| 运行时 | G1-PIT / G2 证据 / G3 口径 / G4 本体 / G5 覆盖度 / G6 形式化 / G7 发布 | 流水线各阶段出口 |
| 开发期 | schema 校验 / gold set 回放 / 口径基准算例回归 | 每次提交 |
| 制品 | DC1–DC6 / R7 / M7 账本 / 派生视图对账 | 每次文档提交（见 [SPEC_PROCESS §7](../../SPEC_PROCESS.md)） |

## 6. 测试策略

| 层 | 内容 | 对应门禁 |
|----|------|---------|
| 单测 | 纯函数：ID 生成、口径求值、映射解析 | G3 |
| 契约测试 | Connector 契约与 ODCS schema 的一致性 | 开发期门禁 |
| gold set 回放 | 抽取与 claim 判定的回归 | 开发期门禁 |
| 口径基准算例回归 | 每个口径的 golden vector | 开发期门禁（待 P-013 落地） |
| 切片化评测 | 按来源类型/语言/文档类型/年份分层 | G5 |

## 7. 回滚与迁移

- **知识层**：每条版本线独立回滚（DESIGN §7.4），发布回滚以 `release_version` 为单位，manifest 记录快照与管线运行指纹。
- **文档层**：本仓每次改造留备份（如 `DESIGN.md.bak-pre-move`），可整文件回退。
- **迁移**：四条版本线的映射关系在 DESIGN §7.2 固定，不依赖运行态。

## 8. 风险与回退

| 风险 | 影响 | 回退 |
|------|------|------|
| FIBO / FIRE 对齐映射缺失 | 命名漂移、互操作成本高 | 暂用本地扩展层，登记为 P-012 |
| 口径 DSL 语义未定 | "可复算"落空 | 冻结口径发布，只放行带基准算例的口径 |
| 阈值未校准 | 门禁误判 | 以逐切片对比替代绝对阈值 |
| 上游规范漂移 | 判据失效 | 季度复核 + J-3 版本一致性记录 |

## 9. 实施期留痕规范

实施期每次变更须留：① 变更条目与理由；② 门禁读数；③ 受影响的断言编号（RESEARCH 的 A/B/H 编号）；④ 决策记录（十字段）。留痕落 [M7 证据账本](../../docs/M7_EVIDENCE_LOG.md) 与 [决策登记](../../docs/decisions/DECISION_REGISTRY.md)。

## 10. Review 复核项（Step 6）

| # | 复核项 | 结论 |
|---|--------|------|
| 10.1 | 设计的每个模块在实施规格中有对应产出物 | ✅ §3 |
| 10.2 | 接口签名与 DESIGN 一致，无自相矛盾 | ✅ §4 |
| 10.3 | DESIGN 的不变式在实施规格中有落点 | ✅ §5 |
| 10.4 | 无"设计未覆盖的实施" | ✅ 本仓不产出实现 |
| 10.5 | 外部复用证据结构完整（DC6 五节） | ✅ §11 |
| 10.6 | 复用决策词表命中且给了拒绝理由与代价 | ✅ §11.3 |
| 10.7 | 锚点可回溯（源码行号或 hash） | ✅ §11.2 |

## 11. 外部复用证据

### 11.1 外部方案扫描

| 候选 | 许可证 | 适配度 | 覆盖的环节 | 结论 |
|------|-------|-------|-----------|------|
| ODCS（Open Data Contract Standard v3.2.0） | Apache-2.0 | 高——机器可读、可版本化、自带 SLA 与质量规则位 | Connector 契约（DESIGN §3.2） | 采纳为契约底座，只加 `x-finance.*` 扩展位 |
| OpenMetadata | Apache-2.0 | 高——catalog/lineage/quality/governance 合图且提供 MCP | 治理面与 agent 访问面（DESIGN §8.6 / §9.3） | 采纳为形态对标，**不绑定实现** |
| OpenRefine reconciliation | Apache-2.0 | 中高——标准 reconciliation API 覆盖实体解析/字段匹配/重复检测 | 消歧流水线（DESIGN §5.2） | 采纳为候选生成与属性匹配的标准机制 |
| RelBench v2 | MIT | 中——固定时间切分范式可借鉴，数据集本身不适用 | 时点正确门禁（DESIGN §3.8） | 采纳其切分语义，不引入其数据 |
| formal-mathfin | MIT | 中高——Lean 4 数学金融库含 blueprint 与无套利定理 | 形式化门禁 Tier A（DESIGN §8.4） | 采纳为命题族与组织方式的范式 |
| FIBO | 开放本体（见 RESEARCH A-16，分层 T2） | 中——业务本体，不覆盖研究线 | 业务实体的上位对齐层（DESIGN §2.6） | 采纳为**外部对齐层**，研究线仍自建 |
| FIRE 数据集 | 学术数据集（见 RESEARCH A-09） | 中——13 类实体 / 18 类关系可作分类法映射源 | 学术概念线类目对齐（DESIGN §2.2） | 采纳为映射源，不作为本体本体 |

### 11.2 源码级锚点

| 复用对象 | 锚点 | 复杂度 | 复用形态 |
|---------|------|-------|---------|
| 上游 DC 契约校验器 | [dc_validator.py M2 front-matter 判据](../../scripts/dc_validator.py#L121) | 低——单文件 stdlib，无第三方依赖 | **原样复用**（零改动） |
| 上游 M7 账本校验器 | [m7_stats.py 样本表解析](../../scripts/m7_stats.py#L203) | 低——表头名序即契约 | **原样复用**（零改动） |
| 上游派生视图对账器 | [repo_stats.py 仓根推导](../../scripts/repo_stats.py#L34) | 中——stats 块与 prose 模式双层 | **原样复用**（零改动） |
| 上游 DC 契约文本 | [源项目·PLAN.md DC6 条款](%SPEC_WORKFLOW_ROOT%/spec/doc-contract/PLAN.md#L142) | 低——只读引用 | 引用 |
| 上游断言框架 | [源项目·ASSERTION_EVIDENCE_FRAMEWORK.md](%SPEC_WORKFLOW_ROOT%/docs/ASSERTION_EVIDENCE_FRAMEWORK.md) | 低——只读引用 | 适配层 + 指针 |
| NVIDIA auto-ontology 取证快照 | @e62db417d7bcf4a0172af0e24f9eab7320217e9c | 低——仅作取证时点锚 | 证据锚点 |
| `%TEXTBOOK_ROOT%` 门禁与判决 | `%TEXTBOOK_ROOT%\scripts\gatekeeper.py`、`critic.py` | 低——可直接调用 | **待调用**（本期未绑定） |
| `%PAPER_ROOT%` 可运行实现 | `%PAPER_ROOT%\paper_cli`（45 源文件，排除 `__pycache__` 字节码；内容锚见 RESEARCH §2.4） | 中——需适配金融域 | **待调用**（本期未绑定） |
| `%SEMANTICA_ROOT%` 本体评测 | `%SEMANTICA_ROOT%\semantica\ontology\ontology_evaluator.py` | 中——需领域适配 | **待调用**（本期未绑定） |

> **锚点形态说明**：上游与外部对象用 `#L<行号>`（本机文件）或 `@<hash>`（外部仓库树快照）承载；**本机外部仓**（`%PAPER_ROOT%` / `%TEXTBOOK_ROOT%` / `%SEMANTICA_ROOT%`）以**路径 + E1 可复算读数**承载，不写仓内相对链接（DC3 档 4）。

### 11.3 复用决策

决策: Adapter

**含义**：**采纳上游的契约与工具本体**（三校验器零改动直接运行、DC1–DC6 判据直接承继、断言框架与决策契约以适配层 + 指针引用），**并在金融域之上做边界适配**（ODCS 扩展位、OpenMetadata 形态对标、reconciliation 机制嵌入），**不 fork** 上游代码，**不 Build** 自研校验器。

**为何不 fork 上游校验器**：fork 会产生双份真值源，违反本仓"声明 = 重数 + 单一真值源"纪律；上游判据变更时本仓将静默落后。

**为何不 Build 自研校验器**：DC 契约判据已由上游以机器可读形式固化（[源项目·dc_validator.py](%SPEC_WORKFLOW_ROOT%/scripts/dc_validator.py)），自研会重复实现同一判据且无增量信息。

**拒绝理由**：① 拒绝把上游校验器改造成 finance2kg 专用分支——适配只发生在**被校验的制品形态**（front-matter / 视图结构），不需要改判据；② 拒绝自研 DC 校验器——见上。

**代价**：本仓必须接受上游判据的**边界**——例如上游 `repo_stats` 的 prose 模式库是针对上游自身内容形态设计的，本仓的派生视图若与其模式库不匹配，只能以**登记偏离**（COMPLIANCE_TABLE）处理，不能改判据。

**决策主体**：Mavis（finance2kg 仓 Agent）+ 用户裁决「在 `%F2K_ROOT%` 自建同构 Spec 结构 + 全量合规」。

### 11.4 集成与回退

**集成路径**：① 上游三校验器原样放入 `scripts/`，仓根由脚本父目录推导，零配置；② 上游模板原样放入 `spec/templates/`，供本仓新建 feature 时套用；③ 上游契约以**适配层 + 指针**接入，`upstream` 字段声明权威源路径；④ 本仓制品按 DC1–DC6 组织，由 `dc_validator` 把关。

**回退**：删除 `scripts/` 与 `spec/templates/` 即可脱离上游校验面，制品不受影响（校验器只读）。**回退成本为零**——这是选择"原样复用 + 适配层"而非"内嵌改造"的核心原因。

**升级路径**：上游版本变更时，按 [PROGRESS P-015](../../docs/PROGRESS.md) 与 [COMPLIANCE_TABLE §7](../../docs/COMPLIANCE_TABLE.md) 的**季度回流通道**执行——① 重跑三校验器读数；② 比对上游版本行与本仓 `upstream` 钉住值（DC5 / J-3）；③ 差异登记进 [COMPLIANCE_TABLE](../../docs/COMPLIANCE_TABLE.md) 的「结论（处置）」列（偏离登记节 §6）；④ 留 M7 样本行。（原指向 `SPEC_PROCESS §9` 有误——该节为「边界与诚实声明」，不含回流通道条款。）

### 11.5 验证锚点

| 锚点类型 | 内容 | 状态 |
|---------|------|------|
| **golden vector** | 每个口径的"输入 + 期望输出"基准算例 | **待落地**（P-013）——规格已定（DESIGN §2.8），本体数据尚未产出 |
| **上游测试** | 三校验器的内嵌 selftest（`dc_validator --selftest`、`m7_stats --selftest`、`repo_stats --selftest`） | **可复跑**——随上游原样复用 |
| **补丁清单** | 本仓对上游校验器的改动：**零**（三文件按字节复制，未做任何编辑） | ✅ 已核验 |

> **验证锚点的诚实说明**：本仓当前**没有**端到端 golden vector（无实现即无口径数据），因此 §11.5 的三项中只有两项可用。缺口已登记为 P-013，**不伪装为已具备**。

## 12. 诚实声明

1. 本文件描述的是**实施规格**，不是实施实录；本仓无任何可运行实现。
2. Phase 0–7 的"退出标准"是可交付的**文档制品**，不是可运行的系统验收。
3. 外部方案的对标结论基于 RESEARCH 的取证等级；T2 来源的 FIBO 一条不得单独支撑阻断性结论。
4. 上游校验器"零改动"这一锚点可由字节比对复算——见 §11.5 补丁清单行。