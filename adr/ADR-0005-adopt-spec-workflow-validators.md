# ADR-0005 · 复用上游三校验器与模板

---

id: F2K-ADR-0005
type: adr
version: 1.1
status: accepted
date: 2026-12-23
depends: [F2K-ADR-0001]
upstream: null

---

## 背景

上游三校验器 `dc_validator.py` / `m7_stats.py` / `repo_stats.py` 是 DC1–DC6 与 R7、派生视图判据的**机器可读定义**。它们以脚本父目录推导仓根、以固定相对路径读取 `docs/M7_EVIDENCE_LOG.md` / `CODE_WIKI.md` / `docs/PROGRESS.md` / `spec/` / `adr/` / `scripts/` / `.pre-commit-config.yaml`，**仓形态无关**。

同时，上游 DC6 要求实施文档含五节外部复用证据与 `Adopt / Adapter / Fork / Build` 决策词表。

## 决策

**采用上游三校验器与四件套模板的原样副本，零改动**（`Adopt`），并在**被校验的制品形态**上做适配，不改判据：

- `scripts/` 下放三个校验器原文件；
- `spec/templates/` 下放上游六份模板原文件；
- 上游的断言框架与决策记录契约以**适配层 + 指针**接入（`upstream` 字段声明权威源），不复制全文。

DC6 五节外部复用证据落在 [IMPLEMENTATION.md §11](../spec/finance2kg-knowledge-engineering/IMPLEMENTATION.md)。

## 论证

- **为什么 Adopt 而非 Fork**：fork 会产生双份真值源。上游判据变更时本仓将静默落后——这正是上游 ADR-0006 决策 5 要避免的"双份并存"问题。
- **为什么 Adapt 而非直接复制上游框架全文**：上游 AEF 与决策记录契约的**判据**（词表、双源规则、十字段）是需要承继的，但**全文副本**会随上游演进而漂移。本仓用适配层登记"上游判据在本仓落到哪个文件、哪个位置、由哪个校验器对账"，副本漂移风险归零。
- **为什么三校验器可直接跑**：它们的仓根由 `__file__` 推导，不依赖 cwd 或上游仓路径；改动本仓目录结构不会使其失效。

## 影响

- 本仓接受上游判据的**边界**：`repo_stats` 的 prose 模式库面向上游自身内容形态，本仓派生视图若与之不匹配，只能以**登记偏离**处理，不能改判据（见 [COMPLIANCE_TABLE](../docs/COMPLIANCE_TABLE.md)）。
- 上游版本升级时按 [PROGRESS P-015](../docs/PROGRESS.md) 与 [COMPLIANCE_TABLE §7](../docs/COMPLIANCE_TABLE.md) 的季度回流通道处理：复跑三校验器 → 比对版本行 → 差异登记 → 留 M7 样本行。（原指向 `SPEC_PROCESS §9` 有误——该节为「边界与诚实声明」，不含回流通道条款。）

## 状态

**accepted**（2026-12-23）。复审触发：上游校验器语义变更或本仓目录结构大幅调整。

## 决策记录（record_decision 字段映射）

| 字段 | 值 |
|------|-----|
| category | adr |
| scenario | 本仓需具备 DC1–DC6 与 R7 的机械门禁；自研会重复上游已固化的判据，fork 会产生双份真值源 |
| reasoning | 三校验器仓形态无关且以 __file__ 推导仓根，可直接运行；fork 导致上游判据变更时本仓静默落后；上游框架全文副本会随上游演进而漂移，适配层可把漂移风险归零 |
| outcome | 原样复用上游三校验器与模板（Adopt），断言框架与决策契约以适配层加指针接入（Adapter），不改判据，只适配被校验的制品形态 |
| confidence | 0.9 |
| entities | scripts/dc_validator.py, scripts/m7_stats.py, scripts/repo_stats.py, spec/templates/, F2K-ASSERTION, F2K-DECISION-RECORD |
| decision_maker | Mavis（finance2kg 仓 Agent） |
| metadata | {"adr_id": "F2K-ADR-0005", "status": "accepted", "severity": "P2", "reuse_decision": "Adopt"} |
| valid_from | 2026-12-23 |
| valid_until | null |