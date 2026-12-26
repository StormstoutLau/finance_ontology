# ADR-0006 · git 初始化与双仓脱敏发布（C-3 裁决落地）

---

id: F2K-ADR-0006
type: adr
version: 1.0
status: accepted
date: 2026-12-26
depends: [F2K-ADR-0001, F2K-COMPLIANCE-TABLE]
upstream: null

---

## 背景

判定表偏离行 C-3（本仓无 git 版本控制，J-2「提交已推送」判据无对应面）自建仓起登记为「**登记 + 待裁决**——这是用户的决策，不是技术阻塞」。2026-12-26 用户裁决落地：初始化 git，远程仓 `github.com/StormstoutLau/finance_ontology` 已建立，且要求建立**脱敏机制**。

敏感面机械扫描（2026-12-26，全仓 56 文件）结论：脱敏面收敛为**本机盘符路径两类**——F 盘绝对路径 2288 处 / 36 文件（重灾区为审计基线 `.sha256` 三件与 RAW 原始输出，占 82%）、D 盘绝对路径 353 处 / 13 文件（DESIGN 及历史快照对 `%PAPER_ROOT%` / `%TEXTBOOK_ROOT%` 的参考）；用户名 / 邮箱 / GitHub ID 全仓零命中。这些绝对路径是**审计复算性的组成部分**（复算命令、A-E1 内容锚、SHA-256 基线行格式 `<哈希>  <绝对路径>`），**不可原地脱敏**——原地改写会同时破坏基线的字节级对账与「不改历史正文」纪律。

## 决策

1. **真值仓 git 化**（`%F2K_ROOT%`，分支 `main`，对齐上游）：`.gitattributes` 全仓 `* -text` 锁定字节精确（覆盖任何全局/系统层 autocrlf，SHA-256 基线与 A-E1 内容锚不受行尾转换影响）；初始提交为**当前态单一快照，不伪造逐轮历史**（治理轮次由 front-matter 版本行、M7 证据账本承载）；提交门禁 = 三校验器（`.pre-commit-config.yaml` 已预置，hook 安装为用户侧动作，未安装期间由提交纪律人工执行）。
2. **双仓结构**：真值仓含真实路径、**永不外推**；发布仓（`%F2K_PUBLISH_ROOT%`）= `scripts/sanitizer.py` 生成的**机械脱敏投影**，是**对 GitHub 的唯一出口**。
3. **脱敏规则显式登记**（详见 [PUBLISHING.md](../docs/PUBLISHING.md) 与 sanitizer 源码）：9 条路径映射（`%SPEC_WORKFLOW_ROOT%` / `%SPEC_RUNNER_ROOT%` / `%F2K_ROOT%` / `%F2K_PUBLISH_ROOT%` / `%SEMANTICA_ROOT%` / `%CPP_HUB_ROOT%` / `%FIN_AGENT_ROOT%` / `%PAPER_ROOT%` / `%TEXTBOOK_ROOT%`，各含 `\` 与 `/` 两种形态）替换为 `%…%` 占位符；排除清单（三份 SHA-256 基线 = 投影仓必然失配的无效载荷、`.pre-commit-config.yaml`、sanitizer 自身）；白名单（`D:\Art\wp\` = dc_validator 自测夹具虚构路径，单/双反斜杠两种字面形态均归一匹配）。
4. **推送门禁**：投影生成后全树敏感模式扫描（三类盘符路径模式，正则显式登记于 sanitizer 源码），**残留零命中才允许提交推送**，失败即退出非零、阻断发布。
5. **J-2 双仓口径**：真值仓 commit + 发布仓 push；真值仓自身不设远端。

## 论证

- 绝对路径原地泛化将使判定表「取数方法（可复算）」的命令不可直接执行、基线行与文件字节失配——审计可复算性降级不可接受；双仓把「字节精确的真值」与「可公开的投影」解耦。
- 基线三件在投影仓是**无效载荷**（其断言对象已被替换改变）——排除是如实而非裁剪，排除清单显式登记。
- 全量机械投影 + 显式排除优于「选择发布」（防选择性漂移）；发布仓的真值源单点在真值仓——与 C-2 反副本漂移同一哲学。
- 单一快照提交优于伪造逐轮历史：历史由 M7 账本与版本链承载是本仓既定事实，伪造 commit 序列反而制造第二套失真历史。

## 影响

- 判定表：C-3 转「**已裁决并执行**」；J-1「入库」面成立；J-2 按双仓口径满足；新增偏离行 **C-9**（发布仓 = 脱敏机械投影的自持登记）。
- PROGRESS：P-023 的前置「须先设计非 git 仓 J-1~J-4 人工口径变体」**消失**——git 化后可按标准口径请求上游 CONSUMERS 登记（登记本体仍 pending，根因在上游）。
- 每治理轮收尾流程追加固定步骤：**真值仓 commit → sanitizer 投影 → 发布仓 commit + push**。
- 发布仓不运行动态对账（基线与三校验器锚定真值仓）；发布仓读者经 [PUBLISHING.md](../docs/PUBLISHING.md) 理解占位符语义。

## 状态

**accepted**（2026-12-26，用户指令「按方案执行」）。复审触发：脱敏映射表需扩充（新增真实路径形态）或 GitHub 远端变更。

## 决策记录（record_decision 字段映射）

| 字段 | 值 |
|------|-----|
| category | adr |
| scenario | 判定表 C-3（无 git 版本控制）待用户裁决；用户裁决 git 化并要求脱敏后推送 GitHub；仓内绝对路径为审计复算性组成部分，不可原地脱敏 |
| reasoning | 双仓解耦「字节精确真值」与「可公开投影」；机械全量投影 + 显式排除/白名单优于选择发布；推送门禁敏感残留零命中阻断；单一快照不伪造历史 |
| outcome | 真值仓 git 化（main、* -text 字节精确、三校验器门禁）；发布仓 = sanitizer 机械投影为 GitHub 唯一出口；C-3 结案、J-1/J-2 口径更新、新增 C-9；每治理轮追加投影推送步骤 |
| confidence | 0.9 |
| entities | scripts/sanitizer.py, docs/PUBLISHING.md, docs/COMPLIANCE_TABLE.md, docs/PROGRESS.md, CODE_WIKI.md, github.com/StormstoutLau/finance_ontology |
| decision_maker | Mavis（finance2kg 仓 Agent）+ 用户裁决「初始化 git + 建立脱敏机制」并提供远程仓（2026-12-26） |
| metadata | {"adr_id": "F2K-ADR-0006", "status": "accepted", "severity": "P2"} |
| valid_from | 2026-12-26 |
| valid_until | null |
