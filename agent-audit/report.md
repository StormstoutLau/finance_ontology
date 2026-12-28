# AUDIT-T01 · finance2kg 全仓治理面审计报告（A 站子代理，2026-12-28）

## AUDIT-RESULT

- **PASS 项数 / FAIL 项数 / 总审计项数：13 / 1 / 14**
- 审计环境：模型 `local/qwen3.8-flash-next`，CLI `opencode`，`PYTHONDONTWRITEBYTECODE=1`，只读审计（仅产出本文件）。
- 逐条执行过的命令清单（辅助脚本置于 `/tmp/opencode/`，未写入项目）：
  - `item1.py`：全仓 .md 前 12 行同时含行首 `id:` 与 `version:` 计数，减 `spec/templates/`。
  - `ls adr/*.md`、`ls scripts/*.py`、`ls docs/dev-log/*.md`、`ls spec/templates/*.md` 目录枚举。
  - `item7.py`：M7 §1 首列连续整数行枚举。
  - `item8.py`：M7 §2 分桶表列和 / 行小计 / 合计交叉核验。
  - `item9.py`：CHECKLIST §10.1 逐行算术复算。
  - `item10.py`：以 `dc_validator` M4 权威正则独立重数 RESEARCH §0 的 A/B/H 与 §10.1 四项。
  - `item11.py`：CODE_WIKI §9 每行版本 token 与链接目标 front-matter `version:` 逐行比对。
  - `item12.py`：按 `repo_stats` T7 口径（`RE_VIEW_CARRIER=CODE_WIKI|README|evidence\.svg`）机械重数视图层合计。
  - `item13.py`：按 `repo_stats` 枚举器口径重算七项计数（含 `RE_P_TASK=^\|\s*P-\d{3}\s*\|`）。
  - `grep` 逐字提取 DESIGN / IMPLEMENTATION / CHECKLIST 头部「基于…」引用行与四文档 front-matter。

## 逐项结论

| 项 | 实测值 | 声明值 | 判定 | 依据（文件与行号） |
|---|---|---|---|---|
| 1 受管面计数 | 38 带 front-matter .md − 6 templates = **32** | 计 **32** 个 | PASS | docs/COMPLIANCE_TABLE.md:53 |
| 2 ADR 文件 | `adr/*.md` = **8**（ADR-0001~0007 + README.md） | ADR 文件 8 份（7 份 ADR + 1 份索引 README） | PASS | CODE_WIKI.md:150 |
| 3 校验脚本 | `scripts/*.py` = **4** | 校验脚本 4 个 | PASS | CODE_WIKI.md:150 |
| 4 开发日志 | `docs/dev-log/*.md` = **4** | 开发日志 4 篇 | PASS | CODE_WIKI.md:150 |
| 5 上游模板 | `spec/templates/*.md` = **6** | 模板 6 份 | PASS | CODE_WIKI.md:150 |
| 6 任务条目 | `RE_P_TASK` 命中 = **39** | 待办条目 39 项 | PASS | CODE_WIKI.md:150；docs/PROGRESS.md |
| 7 M7 样本行 | §1 首列连续整数 **1..46**，计 46 | M7 样本 46 行 | PASS | CODE_WIKI.md:150；docs/M7_EVIDENCE_LOG.md:21-72 |
| 8 M7 分桶算术 | 各载体行和 = 合计行 = **132**；§5 form2_total = 132 | 形态 II 合计 132 | PASS | docs/M7_EVIDENCE_LOG.md:104,142 |
| 9 CHECKLIST §10.1 | 8 类行每行 总数=通过+失败+待办 全成立；总计 56/52/0/4 = 类行求和 | 56/52/0/4 | PASS | CHECKLIST.md:146-156 |
| 10 CHECKLIST §9 对账 | A=**62** / B=**10** / H=**2**；§10.1 四项 56/52/0/4，与机械重数一致 | 62/10/2；56/52/0/4 | PASS | CHECKLIST.md:128-138 |
| 11 CODE_WIKI §9 版本行 | 25 个版本 token 中 24 行一致，**1 行失配**：COMPLIANCE_TABLE 声明 v1.26 ≠ front-matter 1.28 | 逐行一致 | **FAIL** | CODE_WIKI.md:179 vs docs/COMPLIANCE_TABLE.md:7 |
| 12 evidence.svg 数值 | 样本 **46** / 形态 II 合计 **132** / 视图层 **29**；视图层机械重数 = 19+0+1+5+4 = 29 | 46 / 132 / 29 | PASS | docs/evidence.svg；docs/M7_EVIDENCE_LOG.md:104,142 |
| 13 判定表 §5 七项 | spec feature 1 / ADR 8 / dev-log 4 / scripts 4 / templates 6 / hooks 3 / progress 39 —— 逐项等值 | 1/8/4/4/6/3/39 | PASS | docs/COMPLIANCE_TABLE.md:84 |
| 14 DC5 版本引用 | DESIGN→调研 v1.14=RESEARCH 1.14；IMPL→设计 v1.19=DESIGN 1.19、→调研 v1.14=RESEARCH 1.14；CHECKLIST→实施 v1.17=IMPL 1.17、→设计 v1.19=DESIGN 1.19 —— 5 处全一致 | 全一致 | PASS | docs/COMPLIANCE_TABLE.md:58；DESIGN.md:18；IMPLEMENTATION.md:18-19；CHECKLIST.md:18-19 |

## FAIL 明细

### 项 11 — CODE_WIKI §9 文档索引版本 token 与目标 front-matter 失配

**定位 1**：`CODE_WIKI.md:179`（§9 文档索引表 COMPLIANCE_TABLE 行，版本列）

原文引文：

```
| [docs/COMPLIANCE_TABLE.md](./docs/COMPLIANCE_TABLE.md) | v1.26 | 上游符合性判定表（……v1.26 = P-014 解除轮级联：DC1 受管面 32 / §4 决策 30 条 / §5 视图行与 M7 行读数修正） |
```

**定位 2**：`docs/COMPLIANCE_TABLE.md:7`（该文件 front-matter）

原文引文：

```
version: 1.28
```

**实测读数命令与输出**（`/tmp/opencode/item11.py`，逐行比对 §9 全部 32 行）：

```
line   declared  frontmatter  path
 179     v1.26         1.28  ./docs/COMPLIANCE_TABLE.md  <<< MISMATCH
MISMATCHES: 1
   (179, './docs/COMPLIANCE_TABLE.md', 'v1.26', '1.28')
```

其余 24 个带版本 token 的行（RESEARCH v1.14、DESIGN v1.19、IMPLEMENTATION v1.17、CHECKLIST v1.18、SPEC_PROCESS v1.5、M7 v1.30、PROGRESS v1.23、批次规划 v1.3、B0 v1.0、断言框架 v1.3、决策契约 v1.1、DECISION_REGISTRY v1.8、各 audit 件、SOURCE_QUALITY v1.2、NOISY v1.3、PUBLISHING v1.2）逐行一致；`—` 版本行（sha256 / txt / dev-log / feature 目录）无 front-matter，按口径跳过。**唯一失配站点**：COMPLIANCE_TABLE 索引行仍写 v1.26，而该文件 front-matter 已升至 1.28（v1.27 / v1.28 两轮变更未级联回 CODE_WIKI §9 索引）。

## 观察（非失配的改进建议）

1. **项 10 口径提示（非失配）**：对 RESEARCH §0 的 A 类断言，若用裸 `grep -c '【A】'` 得 65，而权威正则 `dc_validator` M4 `RE_A=(?:^|\|\s*)【A】`（re.M）得 62——差 3 处为正文反引号内的散文提及（RESEARCH.md 第 25、71、196 行），被权威正则正确排除。声明值 62 与权威口径一致，判定 PASS；仅提示后续审计者勿以裸 grep 计数误判。

2. **项 11 根因与既有治理模式同形**：该失配属本仓自身在 M7 反复登记的「派生视图欠账 / 跨轮级联漏跑」同型（见 COMPLIANCE_TABLE.md:124「固定刷新清单」明列「§2 DC5 引用行 / §5 视图行」为跨轮易漂移读数）。CODE_WIKI §9 索引行不在 `repo_stats` 的 pattern 监控面内（该面仅覆盖 §6 散文读数与 §10 机读块），故 front-matter 升版未触发门禁告警。建议：将 §9 版本列纳入 `repo_stats` 对账（版本 token ↔ 目标 front-matter），或纳入每轮固定刷新清单。

3. **视图层合计的载体口径**：项 12 的 29 依赖 `repo_stats` `RE_VIEW_CARRIER=CODE_WIKI|README|evidence\.svg` 匹配 M7 §2 载体名（CODE_WIKI 视图层 19 + README 视图层 0 + adr/README 1 + discoveries/README.md 5 + evidence.svg 4）。该口径为 v1.1 人工定义，`adr/README` 与 `discoveries/README.md` 因含 "README" 子串被纳入——与 CODE_WIKI.md:151 括注「含 discoveries 索引与 evidence.svg 节点」一致，非缺陷，仅记录判定链以便复核。
