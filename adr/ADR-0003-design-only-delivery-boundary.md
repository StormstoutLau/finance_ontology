# ADR-0003 · 仅设计文档的交付边界

---

id: F2K-ADR-0003
type: adr
version: 1.2
status: superseded
date: 2026-12-23
depends: [F2K-ADR-0001]
upstream: null

---

## 背景

上游十步流程的 Step 9 是"实现（编码）"，Step 10 是"实现审计"。finance2kg 的实际交付形态是**仅设计文档**——不产出可运行文件（用户在设计阶段已确认：架构设计、schema 与规则设计、质量门禁设计；不含完整实现、部署、压测）。

这带来三个契约问题：

1. 上游 CHECKLIST 的 `status` 词表里，`design` 类**一般档**是 `draft / in-review / verified / superseded`，而 CHECKLIST 实例档是 `pending / accepting / accepted`——"验收通过"必须落在**实例档**；
2. Step 10 的 ADD 审计对象从"代码"改为"制品与门禁读数"，需要显式登记；
3. 性能类验收项在无实现时**既不能通过也不应判失败**——必须计入"待办"而非"失败"。

## 决策

1. 交付形态锁定为**仅设计文档**：本仓零可运行实现、零数据样本、零模型产物。
2. 上游 Step 9 **显式登记为不适用**（裁剪，非遗漏），Step 10 的审计对象改为"制品与门禁读数"。
3. [IMPLEMENTATION.md](../spec/finance2kg-knowledge-engineering/IMPLEMENTATION.md) 定位为**实施规格与契约**，不是实施实录；文中"已实现"一律指"设计已定稿"。
4. [CHECKLIST.md](../spec/finance2kg-knowledge-engineering/CHECKLIST.md) 的功能 / 性能类验收项按**设计层完备性**裁剪；需实现才能验的项一律计入"待办"并挂 [PROGRESS](../docs/PROGRESS.md) 的 P-013 / P-014。

## 论证

- "不适用"与"遗漏"必须可区分：把 Step 9 静默跳过会让流程覆盖度失真；显式登记裁剪理由是上游 §批次档位与裁剪理由记录的同构要求。
- 把无实现项判"失败"是**度量失真**——失败意味着"做了但没做对"，而这些项根本没条件做。计入待办才如实。
- 实施文档保留在管道中仍有价值：它是契约（接口签名、口径语义、门禁判据）与复用证据的唯一载体，且是 Step 9 启动时的施工依据。

## 影响

- 本仓不产出代码类制品；[PROGRESS](../docs/PROGRESS.md) 的 P-014 标记为 `blocked`，阻塞原因是**用户裁定的交付边界**，不是技术资源。
- **修订注记（2026-12-28，v1.2）**：决策 1（交付形态锁定）与决策 2（Step 9 不适用登记）已由 [ADR-0007](./ADR-0007-unlock-implementation-and-b0-start.md) 取代——用户解除交付边界，P-014 转 in-progress（B0 实施启动）；决策 3（实施规格定位）与决策 4（验收裁剪逻辑）在实现期继续适用于未完成项；本行 P-014 blocked 表述为历史时点事实，按「修正不抹除」保留。
- 解除该边界是**用户的决策**：一旦解除，Step 9 启动，P-014 转 `pending`。

## 状态

**accepted**（2026-12-23）。复审触发：用户明确要求进入实现阶段。

## 决策记录（record_decision 字段映射）

| 字段 | 值 |
|------|-----|
| category | adr |
| scenario | 上游流程含编码与实现审计，而 finance2kg 的交付形态是仅设计文档，Step 9 无法执行 |
| reasoning | 显式登记裁剪可保持流程覆盖度可核验；把无实现项判失败属度量失真；实施文档作为契约载体仍有价值且是 Step 9 的施工依据 |
| outcome | 交付形态锁定仅设计文档；Step 9 显式登记不适用；Step 10 审计对象改为制品与门禁读数；无实现条件项计入待办并挂 P-013 / P-014 |
| confidence | 0.9 |
| entities | SPEC_PROCESS.md, IMPLEMENTATION.md, CHECKLIST.md, PROGRESS.md, P-014 |
| decision_maker | Mavis（finance2kg 仓 Agent）+ 用户确认「仅设计文档，不产出可运行文件」 |
| metadata | {"adr_id": "F2K-ADR-0003", "status": "accepted", "severity": "P2"} |
| valid_from | 2026-12-23 |
| valid_until | null |