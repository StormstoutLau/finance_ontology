# ADR-0007 · 解除仅设计文档交付边界 · 进入 B0 实施启动

---

id: F2K-ADR-0007
type: adr
version: 1.0
status: accepted
date: 2026-12-28
depends: [F2K-ADR-0003, F2K-DEC-026, F2K-BATCH-PLAN]
upstream: null

---

## 背景

[ADR-0003](./ADR-0003-design-only-delivery-boundary.md) 于 2026-12-23 将交付形态锁定为**仅设计文档**（零可运行实现、零数据样本、零模型产物），P-014（Step 9 实现阶段）自此 blocked——阻塞原因是用户裁定的交付边界，非技术资源。

此后总纲层完成了全部可推进治理：外部 A 级锚点 62 条（假设区仅余 H3 不可判定 / H7 实施期两条结构性留白）、三轮异基座独立审查（22 条发现全部处置）、批次规划 [IMPLEMENTATION_BATCH_PLAN](../docs/IMPLEMENTATION_BATCH_PLAN.md)（B0~B6 七批 + 里程碑 M-0~M-6，门禁数值真值源单点于 DESIGN §9.5）、发布链闭环（真值仓 commit → 投影 → 发布仓 push 全自动）。用户于 2026-12-28 裁决：**解除交付边界，进入 B0 实施启动**。

## 决策

1. **解除** ADR-0003 决策 1 的交付形态锁定（仅设计文档）；P-014 由 blocked 转 **in-progress**——B0 实施启动批（批次规划 B0 行 = DESIGN §9.5 P0 地基）开工。
2. **取代范围**：仅取代 ADR-0003 的「交付形态」条款（决策 1 与决策 2 的「Step 9 不适用」登记）。ADR-0003 的**验收裁剪逻辑**（无实现项计入待办而非失败）与**实施规格定位**（IMPLEMENTATION 是契约面而非实录）在实现期继续适用于未完成项；CHECKLIST 的实现期验收项（2.12 / 性能类）仍按 P-014 逐批收口，不因解除而追溯判定。
3. **DEC-026 前置生效**：spec 四文档定位 = 路线总纲、不可直接实施——施工依据 = **实施级细化设计**（B0 批为 [B0_DETAIL_DESIGN](../docs/B0_DETAIL_DESIGN.md)），不得按 DESIGN 正文直接施工；细化设计是 B0 门禁验收的对象之一。
4. **门禁纪律不降级**：B0 退出门禁 = 批次规划 B0 行（空图谱可发布；G0–G2 与 G1-PIT 门禁可运行；manifest + checksum 校验通过；as_of 绑定与 vintage 字段贯通）——未达标则延期，不降低阈值（承 DESIGN §9.5）。

## 论证

- 解除时点选在批次规划定版（P-038）之后——B0 有明确的任务面、门禁与里程碑（M-0），避免「解除后无施工依据」的空窗。
- DEC-026 的细化设计前置未被解除动作绕过：解除的是「不做实施」，不是「总纲可直接施工」——两层约束正交，本 ADR 只动前者。
- ADR-0003 的裁剪逻辑保留：已按设计层裁剪通过的验收项（E1 证据）不追溯重判；实现期验收从批次门禁重新起算，两套判据不混用。

## 影响

- PROGRESS P-014 转 in-progress（验收标准更新为 B0 退出门禁）；三域表「实现」行与执行顺序同步。
- ADR-0003 status 转 **superseded**（取代范围见本 ADR 决策 2）；CHECKLIST 2.12 与性能类待办项维持待办、逐批收口。
- 实施期制品（代码 / 数据 / 模型产物）自此允许产出；治理轮纪律（M7 账本、三校验器、每轮投影推送）继续适用于全部新增面。
- M7 账本新增 E2（运行时脚本）/ E3（静态读码绑 hash）级证据形态自此可产生；实施期样本与设计期样本同表连续编号。

## 决策记录（record_decision 字段映射）

| 字段 | 值 |
|------|-----|
| category | adr |
| scenario | ADR-0003 交付边界自 2026-12-23 锁定「仅设计文档」；批次规划（P-038）定版后全部可推进治理已闭合；用户裁决解除边界并进入 B0 实施启动（2026-12-28） |
| reasoning | 解除时点选在批次规划定版之后，B0 有明确任务面 / 门禁 / 里程碑；DEC-026 细化设计前置与交付边界正交，只解除前者；ADR-0003 验收裁剪逻辑对未完成项继续适用，两套判据不混用 |
| outcome | P-014 转 in-progress；B0 实施启动批开工（施工依据 = docs/B0_DETAIL_DESIGN.md）；ADR-0003 转 superseded；B0 退出门禁不降级（批次规划 B0 行） |
| confidence | 0.9 |
| entities | docs/PROGRESS.md, docs/IMPLEMENTATION_BATCH_PLAN.md, docs/B0_DETAIL_DESIGN.md, adr/ADR-0003-design-only-delivery-boundary.md, docs/decisions/DECISION_REGISTRY.md, docs/COMPLIANCE_TABLE.md, CODE_WIKI.md, docs/M7_EVIDENCE_LOG.md |
| decision_maker | 用户裁决「解除 P-014 进入 B0 实施启动」（2026-12-28）+ Mavis（finance2kg 仓 Agent，登记与细化设计产出） |
| metadata | {"adr_id": "F2K-ADR-0007", "status": "accepted", "severity": "P2"} |
| valid_from | 2026-12-28 |
| valid_until | null |
