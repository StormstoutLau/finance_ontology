# ADR-0004 · 命名空间登记与前缀分配

---

id: F2K-ADR-0004
type: adr
version: 1.1
status: accepted
date: 2026-12-23
depends: [F2K-ADR-0002]
upstream: null

---

## 背景

上游 DC4 要求：只有**跨文档复用的稳定 ID** 入册；实例级编码不入册（上游的 E1–E5 / A/B/C / H#·B#ID 即属实例级）。

finance2kg 存在三组易撞车的编号：

1. 上游的 `ADR-0004~0011`、`FWK-ASSERTION`、`FWK-DECISION-RECORD`、`RULE-1~6`、`DIS-007~010`——属**外部·上游**命名空间；
2. 上一版评审报告的 `D1–D8`（决策锚点）与设计文档 §0.2 的 `D1–D11`（关键设计决策）——**同号不同义**；
3. 评审报告的 `B1–B17`（盲区）与断言分级的 `B#`（推断类）——**同号不同义**。

## 决策

1. 本仓稳定 ID 一律带 **`F2K-` 前缀**：`F2K-SPEC-PROCESS`、`F2K-ASSERTION`、`F2K-DECISION-RECORD`、`F2K-M7`、`F2K-CODE-WIKI`、`F2K-PROGRESS`、`F2K-ADR-0001~0005`、`F2K-RULE-1~6`、`F2K-P-001~`、`F2K-DEC-001~`。与上游 `FWK-` / `ADR-` / `DIS-` / `RULE-` **不重号**。**本仓 ADR 的文件名与标题沿用 `ADR-000N` 形态**（承上游实际形态，见 [COMPLIANCE_TABLE](../docs/COMPLIANCE_TABLE.md) C-1），**但 front-matter `id` 取 `F2K-ADR-000N`**——前者是显示名，后者是跨仓唯一标识；两者同指一份 ADR。
2. 评审报告的决策锚点改号 **`DA-*`**（Decision Anchor），盲区改号 **`BS-*`**，修订项保留 **`V1.1-*`**；设计文档的 `D1–D11` 保持不变（它才是设计决策的权威命名）。
3. 登记表落 [SPEC_PROCESS.md §5](../SPEC_PROCESS.md)，是唯一登记位点。
4. 实例级编号（断言 A/B/C、取证 E1–E5、假设 H#、样本号）**不入册**，但在正文与命名空间消歧注中显式说明其与上游 token 的关系。

## 论证

- 同号不同义是**语义割集**：两个 `D3` 在同一仓内指向不同对象，任何按编号检索的读者都会误取。
- 前缀分配比"再加一位区分位"更稳：前缀是**命名空间级**的隔离，与上游后续新增同名系列不冲突。
- 登记位点唯一化：上游的教训是视图汇总行欠账多次发生，根因是"同一事实两处表达"。把登记收敛到一处可机械核验。

## 影响

- 上一版评审报告的 `D1–D8` / `B1–B17` 编号在历史制品中保留不改（不改历史正文），新 RESEARCH 使用 `DA-*` / `BS-*`，并在文件头部写明消歧说明。
- 设计文档 §10.3 的变更清单仍引用 `V1.1-*`，与 RESEARCH 附录 B 的修订清单同号同义。

## 状态

**accepted**（2026-12-23）。

## 决策记录（record_decision 字段映射）

| 字段 | 值 |
|------|-----|
| category | adr |
| scenario | 本仓三组编号与上游及内部其他编号撞车（D1–D8 vs D1–D11、B1–B17 vs B#） |
| reasoning | 同号不同义构成语义割集；前缀分配提供命名空间级隔离且与上游新增系列不冲突；登记位点唯一化可机械核验 |
| outcome | 本仓稳定 ID 统一带 F2K- 前缀；评审报告的决策锚点改 DA-*、盲区改 BS-*；登记落 SPEC_PROCESS §5；实例级编号不入册 |
| confidence | 0.9 |
| entities | SPEC_PROCESS.md, RESEARCH.md, DESIGN.md, F2K-RULE-1~6, F2K-P-001~ |
| decision_maker | Mavis（finance2kg 仓 Agent） |
| metadata | {"adr_id": "F2K-ADR-0004", "status": "accepted", "severity": "P3"} |
| valid_from | 2026-12-23 |
| valid_until | null |