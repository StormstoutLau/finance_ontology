# ADR-0001 · finance2kg 作为上游治理体系的下游消费仓

---

id: F2K-ADR-0001
type: adr
version: 1.1
status: accepted
date: 2026-12-23
depends: []
upstream: null

---

## 背景

finance2kg 已产出架构设计方案与独立评审报告两份制品，但**未接入** `%SPEC_WORKFLOW_ROOT%` 的治理体系：没有 front-matter、没有状态词表、没有断言分级、没有证据账本、没有派生视图。

用户指令要求"本框架需要遵守上述规范"。落点选择有三种可能：① 写入上游仓 `spec/<feature>/`；② 在本仓自建同构结构；③ 双轨。

查证上游后得到两个决定性事实：

1. 上游 ADR-0006 **决策 5** 明确：规范来源集中于上游，**符合性判定表本体归各消费仓**，上游只提供三列格式与骨架生成器。
2. `%SPEC_RUNNER_ROOT%` 已 **FREEZE**（只读历史存档），唯一真值迁至 `%SPEC_WORKFLOW_ROOT%\tools\spec_runner\`。

`%CPP_HUB_ROOT%` 是该模式（消费仓自建 `spec/<feature>/` 四件套 + ADR 索引 + 框架副本）的现成先例。

## 决策

**finance2kg 作为 `%SPEC_WORKFLOW_ROOT%` 的下游消费仓，在本仓自建同构 Spec 结构**：

- 制品落在 `%F2K_ROOT%`，**零写入**上游两个仓；
- 上游是**词表与判据的来源**，本仓是**符合性判定的落地**；
- 本仓自维护符合性判定表（[docs/COMPLIANCE_TABLE.md](../docs/COMPLIANCE_TABLE.md)），逐项记录本仓与上游当前版本的差异；
- 制品的 front-matter `upstream` 字段指向其上游权威源路径。

## 论证

| 方案 | 优点 | 否决理由 |
|------|------|---------|
| ① 写入上游 `spec/<feature>/` | 直接受上游 pre-commit 与 CI 管辖 | 上游仓是**高度成熟的共享治理仓**，写入会触发其六道门禁与 CI、要求同步其 CODE_WIKI/PROGRESS 视图行与命名空间登记，改动面大且不可逆；finance2kg 只是其规范的一个**消费方**，不是其 feature |
| ② 本仓自建同构结构（本决策） | 上游零风险；符合性判定归本仓自治；与 Cpp_Hub 先例一致 | 代价：需自维护判定表与回流通道 |
| ③ 双轨 | 上游可检索到 | 代价：双份真值源，违反本仓"单一真值源 + 声明 = 重数"纪律；上游仓写入风险同① |

**关键区分**：上游 ADR-0006 废止了"跟随"语义——`upstream` 字段 **≠** 自动继承声明。本仓的符合性取决于**本仓自身的维护过程**，由判定表与三校验器承载。

## 影响

- 本仓需自建：四文档管道、ADR 目录、治理 docs、三校验器、派生视图、判定表。
- 季度回流义务：上游版本变更时须复算 J-1~J-4 并留 M7 样本行（[PROGRESS](../docs/PROGRESS.md) 的 P-015）。

## 状态

**accepted**（2026-12-23）。复审触发：上游 ADR-0006 失效条件重审到期、或上游规范出现结构性变更。

## 决策记录（record_decision 字段映射）

| 字段 | 值 |
|------|-----|
| category | adr |
| scenario | finance2kg 制品须接入 `%SPEC_WORKFLOW_ROOT%` 治理体系，但上游仓是共享成熟治理仓，写入风险高 |
| reasoning | 上游 ADR-0006 决策 5 规定符合性判定归消费仓；Cpp_Hub 先例证明自建同构结构可行；上游仓写入会触发其 CI 与视图同步义务且不可逆 |
| outcome | 在 `%F2K_ROOT%` 自建同构 Spec 结构，以本仓自维护的判定表承载符合性判定，上游零写入 |
| confidence | 0.9 |
| entities | %F2K_ROOT%, %SPEC_WORKFLOW_ROOT%, %SPEC_RUNNER_ROOT%, %CPP_HUB_ROOT%, docs/COMPLIANCE_TABLE.md |
| decision_maker | Mavis（finance2kg 仓 Agent）+ 用户裁决「在 %F2K_ROOT% 自建同构 Spec 结构 + 全量合规」 |
| metadata | {"adr_id": "F2K-ADR-0001", "status": "accepted", "severity": "P2"} |
| valid_from | 2026-12-23 |
| valid_until | null |