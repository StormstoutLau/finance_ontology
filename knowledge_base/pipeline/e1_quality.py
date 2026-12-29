"""E1 解析产物质检四条强制（B1-T02，纯函数件）。

逐条落位 DESIGN §4.2 强制 1–4 与 §4.5 悬空引用检测；判决语义承 DESIGN §8.7
三值判决：每函数返回 ``{"verdict": "PASS"|"FIX"|"REJECT", "reading": any,
"evidence": any}``。纯标准库，不接数据库。
"""

import re

# 正文引用模式（DESIGN §4.5 编号-公式-正文引用三元组的引用侧）
_REF_PATTERNS = [
    re.compile(r"Equation\s*\((\d+(?:\.\d+)*)\)", re.IGNORECASE),
    re.compile(r"Thm\.\s*(\d+(?:\.\d+)*)"),
    re.compile(r"定理\s*(\d+(?:\.\d+)*)"),
]


def _result(verdict, reading, evidence=None):
    return {"verdict": verdict, "reading": reading, "evidence": evidence}


def check_page_anchor(chunks: list) -> dict:
    """强制 1（页码锚点）：全部 chunk 的 locator.page 非 None → PASS；
    部分缺 → FIX（reading 含缺失清单）；全部缺 → REJECT。"""
    if not chunks:
        return _result("REJECT", {"total": 0, "missing": []},
                       "DESIGN §4.2 强制 1：无 chunk 可检，解析失败须显式")
    missing = [c["chunk_id"] for c in chunks
               if (c.get("locator") or {}).get("page") is None]
    total = len(chunks)
    if not missing:
        return _result("PASS", {"total": total, "missing": []})
    if len(missing) < total:
        return _result("FIX", {"total": total, "missing": missing},
                       "DESIGN §4.2 强制 1：页锚缺失 chunk 清单")
    return _result("REJECT", {"total": total, "missing": missing},
                   "DESIGN §4.2 强制 1：全部 chunk 无页锚")


def check_formula_refs(chunks: list) -> dict:
    """强制 2（公式/表格编号保留）+ §4.5 悬空引用检测：
    正文引用编号（Equation (N) / Thm. N / 定理 N）与 formula 块
    \\tag{N} 定义编号比对，引而未定义 → FIX；无引用无公式 → PASS。"""
    defined = set()
    referenced = set()
    for c in chunks:
        loc = c.get("locator") or {}
        if c.get("chunk_type") == "formula" and loc.get("formula_id"):
            defined.add(str(loc["formula_id"]))
        text = c.get("text") or ""
        for pat in _REF_PATTERNS:
            for m in pat.finditer(text):
                referenced.add(m.group(1))
    dangling = sorted(referenced - defined)
    reading = {"referenced": sorted(referenced), "defined": sorted(defined),
               "dangling": dangling}
    if dangling:
        return _result("FIX", reading, "DESIGN §4.5：悬空引用（引而未定义）")
    return _result("PASS", reading)


def check_table_raw(table_chunk: dict) -> dict:
    """强制 3（表格原始数值）：rows 全部保持字符串原始值（无换算痕迹）→ PASS；
    含非字符串数值 → FIX。"""
    rows = table_chunk.get("rows")
    offenders = []
    if rows is None:
        return _result("PASS", {"rows_present": False, "offenders": []})
    if not isinstance(rows, list):
        return _result("FIX", {"rows_present": True,
                               "offenders": ["rows 非 list"]},
                       "DESIGN §4.2 强制 3：rows 形态非法")
    for r, row in enumerate(rows):
        cells = row if isinstance(row, list) else [row]
        for k, cell in enumerate(cells):
            if not isinstance(cell, str):
                offenders.append({"row": r, "col": k, "value": repr(cell)})
    if offenders:
        return _result("FIX", {"rows_present": True, "offenders": offenders},
                       "DESIGN §4.2 强制 3：非字符串单元格 = 换算痕迹嫌疑")
    return _result("PASS", {"rows_present": True, "offenders": []})


def record_failure(doc_id: str, reason: str, failures: list) -> list:
    """强制 4（解析失败显式登记）：追加失败记录并返回新列表——
    纯函数，不改动入参。ts 由主控侧落库时填实。"""
    entry = {"doc_id": doc_id, "reason": reason, "ts": None}
    return list(failures) + [entry]
