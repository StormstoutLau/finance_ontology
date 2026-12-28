---
id: F2K-B0-DETAIL
type: design
version: 1.1
status: verified
date: 2026-12-28
depends: [F2K-BATCH-PLAN, F2K-ADR-0007]
upstream: null
---

# B0 实施级细化设计 · 实施启动批（P0 地基）

> **定位**：DEC-026 前置的**施工依据**——spec 四文档为路线总纲、不可直接实施，本文档把批次规划 B0 行（= [DESIGN §9.5](../spec/finance2kg-knowledge-engineering/DESIGN.md) P0 地基）细化到**可施工粒度**：文件清单、schema 字段级定义、接口签名、验收位点。**索引式写法**（DEC-028）：判据与语义一律引用总纲章节号，不重复正文。
> **触发链**：用户解除交付边界（[ADR-0007](../adr/ADR-0007-unlock-implementation-and-b0-start.md)，2026-12-28）→ P-014 in-progress → B0 开工，本设计先行。
> **运行时约束**：全部实现 = 纯标准库 Python（与本仓三校验器 / P-012 / P-013 机械核验协议同运行时，无第三方依赖）；全部数据文件 = JSON（机器可读 + schema 自描述）。

## 0. B0 范围与产出边界

| 项 | 内容 |
|----|------|
| 范围 | 批次规划 B0 行任务面：源注册表、规则集、四版本线骨架、manifest、门禁骨架、五层校验、三时间字段与 G1-PIT 骨架、tests/ 布局与 CI 接入 |
| **不在 B0** | 抽取管线（B1）、综合层（B2）、口径库内容（B3——B0 只建空目录）、消歧（B4）、迭代（B5）、服务（B6）；本体 schema 的**业务字段细化**（B0 只落六类记录的骨架字段 + 时间字段，业务字段随 B1/B3 批填充） |
| 状态纪律 | 空图谱即基线——B0 产出**零数据、零模型产物**，全部为 schema / 配置 / 代码骨架；`P0–P2 不做 UI`（DESIGN §9.6 过度工程对策） |

## 1. 目录骨架与文件清单（B0 批创建的全部文件）

```
knowledge_base/
├── ontology/
│   └── schema/records.json          # 六类 canonical 记录骨架 schema（Document / Chunk / Table / EntityRecord / Series / ProvenanceRecord——类目承 DESIGN §3.3）
├── registry/
│   ├── source_registry.json         # 源注册表（B0 落表结构 + 已知源占位登记）
│   └── source_registry.schema.json  # 注册表自校验 schema
├── rules/
│   ├── vocab.json                   # 受控词表（B0 = 空表骨架 + 词表变更流程字段）
│   ├── quotas.json                  # 标签配额（六问完备性 + 配额复审，承 DESIGN §9.6 本体膨胀对策）
│   └── disambiguation.json          # 消歧阈值占位（B4 批填充，B0 只建结构与默认值位）
├── versioning/
│   ├── lines.json                   # 四版本线状态文件（ontology_version / snapshot_id / pipeline_run_id / release_version——语义承 DESIGN §7.1，四线互不重叠）
│   └── releases/                    # release 目录：每个 release 一个子目录（manifest + checksum 落位）
├── quality/
│   ├── gates.json                   # 门禁定义（G0–G7 + G1-PIT 的判据引用与参数——判据真值源 = DESIGN §8.7 门禁表，本文件只登记执行参数）
│   └── gatekeeper.py                # 门禁执行入口（读 gates.json → 逐门禁执行 → 退出码 + 门禁报告）
├── metric_spec/                     # B0 空目录（B3 批填充）
├── tests/
│   ├── test_schema.py               # 记录 schema 自检
│   ├── test_registry.py             # 注册表 schema 校验
│   ├── test_versioning.py           # 版本线状态转换 + manifest 校验
│   ├── test_gates.py                # 门禁骨架可运行（G1-PIT 四检查用例）
│   └── test_time_fields.py          # 三时间字段贯通用例
└── manifest.schema.json             # release manifest 的自校验 schema
```

> 目录树为 B0 **创建清单**（非运行时依赖树）；`knowledge_base/` 与既有治理资产（`scripts/`、`docs/`、`spec/`）并列，互不引用治理校验器（三校验器锚定治理面，B0 门禁锚定数据面——两套门禁独立）。

## 2. 源注册表 schema（source_registry.json）

| 字段 | 类型 | 约束 | 语义引用 |
|------|------|------|---------|
| `source_id` | string | 全局唯一，形态 `S{层级}-{序号}` | DESIGN §3 四级分层（S1 学术 / S2 教学 / S3 公开网络 / S4 专业源预留） |
| `tier` | enum | `S1\|S2\|S3\|S4` | 同上 |
| `odcs_contract` | string | 指向 ODCS 契约文件路径（档 1 相对路径） | DESIGN §3.2（ODCS v3.2.0 + `x-finance.*` 扩展位：复权 / 日历 / vintage / 许可敏感度） |
| `sensitivity` | enum | `public\|internal\|restricted` | DESIGN §6.7 记录级模型路由的输入 |
| `publish_rights` | enum | `derived-ok\|internal-only\|restricted` | IMPL V1.1-15（publish_rights 三档派生继承） |
| `pit_semantics` | object | `{as_of_supported: bool, vintage_field: string\|null, restated_field: string\|null}` | DESIGN §3.8 Point-in-Time 纪律 |
| `health` | object | `{probe: string, last_status: enum, last_check: datetime\|null}` | DESIGN §3.1 健康检查与降级 |

B0 验收：`source_registry.json` 通过 `source_registry.schema.json` 自校验；已知源（%PAPER_ROOT% 资产、公开数据源）占位登记且 `odcs_contract` 字段留待 B3 批逐源补齐（占位值 `null` 合法性由 schema 显式声明——「结构先行、内容随批」）。

## 3. 规则集结构（rules/）

- `vocab.json`：`{version, terms: [{id, label, status}], change_log: [{ts, actor, change}]}`——受控词表 + **词表变更流程字段**（生效后须回放消歧 gold set，承 DESIGN §5.6 规则 4）；B0 = 空表 + 字段结构。
- `quotas.json`：`{per_label_max, per_domain_max, review_cadence}`——标签配额防本体膨胀（DESIGN §9.6）；B0 = 默认值占位（`null` = 未定，B1 批随首批 claim 校准）。
- `disambiguation.json`：`{candidate_recall_threshold, merge_thresholds: {exact, nli_equivalent, human_review}}`——阈值分流结构（DESIGN §5.3 阈值分流）；B0 = 结构 + `null` 值（B4 批定值）。

## 4. 四版本线骨架（versioning/）

`lines.json`：`{ontology_version, snapshot_id, pipeline_run_id, release_version}` 四键各含 `{current, history: [{value, ts, reason}]}`——四线语义互不重叠（DESIGN §7.1）；B0 首值：`ontology_version = 0.1.0`（本体 schema 骨架即 0.x 线）、`snapshot_id / pipeline_run_id / release_version = null`（无数据无管线，B0 空图谱发布时 `release_version` 首次赋值 `0.1.0-empty`——**空图谱可发布**门禁的物化）。

`releases/{release_version}/manifest.json` + `checksum.sha256`：见 §5。

## 5. manifest 格式（manifest.schema.json）

| 字段 | 类型 | 语义引用 |
|------|------|---------|
| `release_version` | string | DESIGN §7.1 |
| `ontology_version` | string | 同上 |
| `contents` | array of `{path, sha256}` | 发布内容逐件哈希（字节精确——承 ADR-0006 `* -text` 纪律） |
| `pipeline` | object | `{model_fingerprint, seed, prompt_hash, input_snapshot_id}`——复现失效对策（DESIGN §9.6：模型升级导致结果漂移）；B0 空图谱时 `null` |
| `gates` | object | `{gate_id: {passed: bool, reading: any}}`——本 release 的门禁读数快照 |
| `created_at` / `tool_versions` | datetime / object | 环境锚（Python 版本、脚本版本） |

B0 验收：`gatekeeper.py verify-manifest` 对 release 目录逐件复算 SHA-256 与 manifest 一致（**manifest + checksum 校验通过**门禁的执行位）。

## 6. 门禁骨架（quality/）

- `gates.json`：每道门禁一条 `{gate_id, title, criterion_ref, params, phase}`——`criterion_ref` 指向 DESIGN §8.7 门禁表行（判据真值源单点于总纲，本文件不复制判据文本）；`phase` 声明门禁生效批次（G1-PIT = B0，其余按批次规划分批启用——G0–G2 在 B0 以「可运行 + 空数据通过」形态到位，运行时门禁 G3+ 随 B2/B4/B6 批启用）。
- `gatekeeper.py`：`run [--gates id[,id]]` / `verify-manifest {release_dir}` / `report` 三个子命令；退出码 = 0 全过 / 1 有阻断；输出 = 门禁报告 JSON（`{gate_id, passed, reading, evidence}`——E2 级证据形态，M7 账本实施期样本可引用）。

## 7. 三时间字段与 G1-PIT schema（本批核心不确定性——DESIGN §9.5 注记项）

**记录级双时间**（transaction_time 后置，承 DESIGN §9.6 双时间对策）：

```
六类 canonical 记录统一附加（records.json 骨架层）：
  valid_from   : datetime   # 业务时间起点（断言 / 观测开始成立）
  valid_to     : datetime | null   # 业务时间终点，null = 现行有效
  known_at     : datetime   # 知识可知时间（出版日 / 公告日——抽取与来源注册表 pit_semantics 映射）
```

**查询级三绑定**（gatekeeper G1-PIT 实现）：

| 检查 | 判据（DESIGN §8.7 G1-PIT 行） | B0 实现位 |
|------|------|------|
| ① 事实类查询未声明 as_of | 拒绝执行 | `gatekeeper.py run --gates G1-PIT`：查询对象无 `as_of` → 退出码 1 + `REJECT(as_of_missing)` |
| ② 缺 vintage | FIX 回炉 | 同上 → `FIX(vintage_missing)`（不阻断、回炉登记） |
| ③ 隐式取最新值 | REJECT 隔离 | 同上 → `REJECT(implicit_latest)` |
| ④ 发布门禁 PIT 抽检 | 抽检通过才放行 | `verify-manifest` 内嵌抽检位：抽检规则参数在 gates.json（B0 = 规则就位、空数据自然通过） |

**不变式**（B0 单测固化）：`known_at ≤ as_of`（先知后查——RESEARCH §3.3 DA-9 取证结论的机制化）；`valid_from ≤ valid_to`（区间自洽）。

B0 验收：`test_time_fields.py` + `test_gates.py` 用例全部通过（**as_of 绑定与 vintage 字段贯通**门禁的执行位）；G1-PIT 四检查在空图谱上「可运行」= 用例存在且通过。

## 8. tests/ 布局与 CI 接入

- 五个测试文件如 §1 清单；测试框架 = `unittest`（纯标准库）；全部测试可 `python -m unittest discover knowledge_base/tests` 一键运行。
- CI 接入（IMPL V1.1-14）：`.github/workflows/ci.yml` 于 B0 首个真值仓 commit 引入（linter / schema 校验 / 单测 / 门禁骨架运行四项）——B0 产出，发布仓为 CI 唯一运行面（真值仓不外推，ADR-0006）。

## 9. B0 退出门禁对账表（批次规划 B0 行逐项映射）

| 批次规划 B0 门禁 | 本设计执行位 | 验收命令 |
|----------------|-------------|---------|
| 空图谱可发布 | §4 `lines.json` 首个 release `0.1.0-empty` + manifest | `gatekeeper.py verify-manifest knowledge_base/versioning/releases/0.1.0-empty` |
| G0–G2 与 G1-PIT 门禁可运行 | §6 gates.json 定义 + gatekeeper 三子命令 | `gatekeeper.py run`（空数据全过，退出码 0） |
| manifest + checksum 校验通过 | §5 contents 逐件 SHA-256 复算 | 同第一条命令 |
| as_of 绑定与 vintage 字段贯通 | §7 三绑定 + 两不变式单测 | `python -m unittest discover knowledge_base/tests` |

---

> **诚实边界**：本设计覆盖 B0 批；B1+ 各批施工前须按同纪律产出各批细化设计（DEC-026 逐批适用）。schema 字段在 B0 施工中允许微调，微调须留痕于 `lines.json` 的 ontology_version history 并同步本设计版本；判据语义以总纲为唯一真值源（本文档任何与 DESIGN 冲突处以 DESIGN 为准）。%PAPER_ROOT% 等源的 `odcs_contract` 逐源补齐属 B3 批（本设计 §2 显式声明占位合法性）。
>
> **v1.1 修订注记（2026-12-29，M7 样本 52）**：补记 B0 施工期两次 schema 微调（B0-T01：Chunk / EntityRecord 判别子改名 chunk_type / entity_type；B0-T02：manifest pipeline 以同级 type 数组 + required 替代 oneOf——语义等价）——两处微调的事实留痕先前仅在任务卡交付说明与 M7 样本行，未按上款约定同步本设计版本与 lines.json history，本轮一并补齐（诚实边界条款的字面执行缺口，合规问询检出）。另注：十步表 Step 9 旧裁剪文本「G0–G7」系笔误，门禁登记以 DESIGN §8.7 实际七道（G0–G5 + G1-PIT）为准（B0-T03 施工时已按总纲落地，此处留痕不回改）。
