# 发布仓机制说明 · finance_ontology 脱敏投影

---

id: F2K-PUBLISHING
type: framework
version: 1.2
status: active
date: 2026-12-26
depends: [F2K-ADR-0006]
upstream: null

---

> **双仓架构**（[ADR-0006](../adr/ADR-0006-git-initialization-and-sanitized-publishing.md)）：本仓（GitHub 上的 `finance_ontology`）是**真值仓的机械脱敏投影**，由真值仓的 `scripts/sanitizer.py` 全量生成——真值仓含本机绝对路径（审计复算命令、A-E1 内容锚、SHA-256 基线行格式的组成部分，不可原地脱敏），**永不外推**；对 GitHub 的全部内容均经本投影管道出口。

## 1. 占位符表（脱敏映射）

文中以下占位符对应真值仓环境的本机路径（正斜杠 / 反斜杠两种形态均已替换）：

| 占位符 | 语义 |
|--------|------|
| `%SPEC_WORKFLOW_ROOT%` | 上游治理仓 `Spec_Workflow`（流程宪法 / 断言框架 / 决策契约的权威源，本仓对其零写入） |
| `%SPEC_RUNNER_ROOT%` | 上游旧 runner 存档（FREEZE） |
| `%F2K_ROOT%` | 真值仓根目录（本投影的源仓） |
| `%F2K_PUBLISH_ROOT%` | 发布仓根目录（本投影的本地落点，推送至 GitHub 远端） |
| `%CPP_HUB_ROOT%` | 上游 CONSUMERS 登记的另一消费仓（Cpp_Hub，上游符合性检查器的既有登记对象） |
| `%FIN_AGENT_ROOT%` | 本机金融资讯提取参考管线资产目录（作为反面对照与证据锚出现在治理文本中） |
| `%SEMANTICA_ROOT%` | 参考基线 `semantica-main`（NVIDIA Auto Ontology 类参考实现目录） |
| `%PAPER_ROOT%` | 本机论文资产目录 |
| `%TEXTBOOK_ROOT%` | 本机教材资产目录（含 git 仓 commit 锚，如 `@e2b4fbd`） |

## 2. 发布面排除清单（显式登记）

以下真值仓文件**不进投影**（非选择性裁剪，逐一登记理由）：

| 文件 | 理由 |
|------|------|
| `docs/audit/INDEPENDENT_PASS_20261223_BASELINE.sha256` | SHA-256 基线断言的是真值仓文件的字节；投影仓文件已被脱敏替换，基线在其内必然失配，属**无效载荷** |
| `docs/audit/INDEPENDENT_PASS_20261224_R2_BASELINE.sha256` | 同上 |
| `docs/audit/UPSTREAM_BASELINE_20261224.sha256` | 同上（594 行上游两仓字节基线） |
| `.pre-commit-config.yaml` | 发布仓不运行真值仓三校验器（对账锚在真值仓） |
| `scripts/sanitizer.py` | 该脚本含真实路径映射表，不得自投影 |
| `docs/audit/INDEPENDENT_PASS_20261228_RAW.txt` | 第三轮审查会话原始输出为**逐字证据档案**——其内含被审查检出项的原文引文（如 F-01 的敏感模式字面量证据）与审查者引用的绝对路径，脱敏替换将破坏「逐字归档」的证据性质；真值仓为唯一权威源（P-039 收尾投影门禁处置，2026-12-28） |

审计基线与零改写证明的原始留痕均在真值仓；投影仓内的审计报告为脱敏替换后的公开版；RAW 原始输出档案自第三轮（2026-12-28）起入排除清单——逐字证据脱敏即失真，不外发。

## 3. 敏感扫描白名单

| 模式 | 理由 |
|------|------|
| `Art\wp` / `Art/wp` | `scripts/dc_validator.py` 自测夹具中的虚构路径（`D:\Art\wp\`），非真实文件系统信息；单 / 双反斜杠字面形态均归一匹配 |
| `` F:/` 跨仓链接 `` | 判定表 DC3 行与 M7 §4 中对跨仓链接**形态模式**的泛指描述（计数口径文本），盘符后为反引号闭合、不指向任何真实路径 |
| `` F:\` 跨仓链接 `` | 上行的反斜杠字面形态（同一泛指条目的两种分隔符写法；不指向任何真实路径）——sanitizer `WHITELIST` 第 4 串，第三轮审查 F-15 检出后补登记 |

推送门禁：投影生成后对全树扫描三类盘符路径模式（正则显式登记于 sanitizer 源码），**残留零命中才允许提交推送**（白名单行放行；失败即阻断，见 ADR-0006）。

## 4. 每治理轮的固定发布流程

1. 真值仓：治理回写完成 → 三校验器全绿 → git commit；
2. 投影：`python scripts/sanitizer.py`（生成 + 自检，敏感残留零命中）；
3. 发布仓：`git add -A && git commit && git push`。

本仓（投影）不做动态对账（M7 账本重数、repo_stats 派生视图对账等门禁锚定真值仓）；治理读数以真值仓为准。
