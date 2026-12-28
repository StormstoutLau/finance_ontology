---
model: local/qwen3.8-flash-next
cli: opencode
sensitivity: local-only
timeout_s: 3000
accept:
  - test -s agent-audit/report.md
  - python3 -c "t=open('agent-audit/report.md',encoding='utf-8').read(); assert 'AUDIT-RESULT' in t and len(t)>1200"
evidence_budget:
  - agent-audit/report.md
---

# 任务 AUDIT-T01：finance2kg 全仓治理面机械审计（第四轮独立审计 · A 站子代理）

## 角色与纪律

你是独立审计会话（非被审制品作者）。**只读审计**：除产出 `agent-audit/report.md` 一个文件外，不得创建、修改、删除项目任何文件；不得运行任何写盘命令（除报告文件本身）；设 `PYTHONDONTWRITEBYTECODE=1`。每项结论必须有机械读数支撑（实际枚举 / 实际运行脚本），不得照抄声明值自证。

## 审计项（逐项机械核验，全部执行）

对工作区根（cwd）逐项核验，每项给出 实测值 / 声明值 / PASS 或 FAIL：

1. **受管面计数**：全仓 .md 文件中，前 12 行同时含行首 `id: ` 与 `version: ` 的文件数，减去 `spec/templates/` 目录下文件数——期望 32；对照 [docs/COMPLIANCE_TABLE.md] §2 DC1 行声明的「计 **32** 个」
2. **ADR 文件**：`adr/` 目录 .md 文件数——期望 8；对照 [CODE_WIKI.md] §6「ADR 文件 8 份」
3. **校验脚本**：`scripts/` 目录 .py 文件数——期望 4；对照 CODE_WIKI §6「校验脚本 4 个」
4. **开发日志**：`docs/dev-log/` 目录 .md 文件数——期望 4；对照 CODE_WIKI §6「开发日志 4 篇」
5. **上游模板**：`spec/templates/` 目录 .md 文件数——期望 6；对照 CODE_WIKI §6「模板 6 份」
6. **任务条目**：[docs/PROGRESS.md] 中行首形如 `| P-0` 开头且第 2 列为任务 ID 的表格行数——期望 39；对照 CODE_WIKI §6「待办条目 39 项」
7. **M7 样本行**：[docs/M7_EVIDENCE_LOG.md] §1 样本登记表中首列为连续整数的行数——期望 46；对照 CODE_WIKI §6「M7 样本 46 行」
8. **M7 分桶算术**：M7 §2 分桶表「合计」行是否等于各载体行之和，且合计 132；对照 §5 hits 机读块的 form2_total
9. **CHECKLIST 验收统计**：[spec/finance2kg-knowledge-engineering/CHECKLIST.md] §10.1 表：每行 总数 = 通过 + 失败 + 待办，总计 = 类行求和；逐行复算
10. **CHECKLIST 对账表**：CHECKLIST §9 表各行「声明值 / 机械读数 / 对账」——机械重数声明对象（RESEARCH §0 的 A / B / 假设区三项、CHECKLIST §10.1 四项）并比对
11. **CODE_WIKI §9 版本行**：CODE_WIKI §9 文档索引表每一行的版本 token（如 v1.30）与该行链接目标文件 front-matter `version:` 值逐行比对——逐行给出一致 / 失配
12. **evidence.svg 数值**：[docs/evidence.svg] 中三个数字文本节点与 M7 §5 hits 块（samples / form2_total）及分桶视图层合计逐项比对
13. **判定表视图行**：[docs/COMPLIANCE_TABLE.md] §5「视图与真值源一致」行括注的七项计数（spec feature 1 / ADR 8 / dev-log 4 / scripts 4 / templates 6 / hooks 3 / progress 39）逐项与实际枚举比对
14. **DC5 版本引用**：[spec/finance2kg-knowledge-engineering/DESIGN.md] 头部「基于调研」行版本 vs RESEARCH front-matter；IMPLEMENTATION 头部「基于设计 / 基于调研」两行 vs DESIGN / RESEARCH front-matter；CHECKLIST 头部「基于实施 / 基于设计」两行 vs IMPLEMENTATION / DESIGN front-matter——逐行比对

## 输出格式（写入 agent-audit/report.md，UTF-8）

```markdown
# AUDIT-T01 · finance2kg 全仓治理面审计报告（A 站子代理，2026-12-28）

## AUDIT-RESULT

- PASS 项数 / FAIL 项数 / 总审计项数
- 审计环境（模型 / 逐条执行过的命令清单）

## 逐项结论

| 项 | 实测值 | 声明值 | 判定 | 依据（文件与行号） |
|---|---|---|---|---|

## FAIL 明细（每条：定位行号 + 原文引文 + 实测读数命令与输出）

## 观察（非失配的改进建议）
```

## 硬约束

- 审计范围为工作区全仓（治理文档 + 实施产物）；不审计 `.git/`、`agent-out/`、`__pycache__/`
- FAIL 判定必须有逐字原文引文（文件路径 + 行号 + 原文），无引证的印象性评论放「观察」
- 不修复任何发现——发现即报告，处置由主控侧裁决
