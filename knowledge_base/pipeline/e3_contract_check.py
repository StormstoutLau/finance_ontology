"""E3 三硬规则机械校验器（B1-T03，纯函数件）。

判决形态承 DESIGN §8.7 三值：每函数返回
``{"verdict": "PASS"|"FIX"|"REJECT", "reading": any, "evidence": any}``。
PASS 继续 / FIX 回炉（携带具体问题，不自动修）/ REJECT 隔离（不进下游）。

三条硬规则语义以 DESIGN §4.3 为准（判据单源，本件只做机械映射，不复制正文）：
  HR1 canonical_id 须自受控词表  -> check_canonical_ids
  HR2 locator 必填                -> check_locator_required
  HR3 未知即未知                  -> check_unknown_fields

纯标准库；不读文件、不发网络——契约与词表经参数注入（本件所有函数不 open 文件）。
"""

# HR3 无 contract 入参时的 required 字段镜像（单源 = contract_v2.json sections；
# 此处仅为满足 check_unknown_fields(extraction) 固定签名而内联，语义不扩不缩）。
_REQUIRED_MIRROR = {
    "methods": ["name", "canonical_id", "family"],
    "theorems": ["name", "locator"],
    "models": ["name", "relation_to", "target"],
    "datasets": ["name"],
    "empirical_findings": ["description", "locator"],
    "claims": ["statement", "claim_type", "subject", "predicate", "evidence_locator"],
    "metric_specs": ["name", "formula", "locator"],
    "factors": ["name", "family"],
    "assets_mentioned": ["raw", "resolved_id", "confidence"],
    "tags": ["topic_path", "evidence_grade"],
}

# HR2 需查 locator 的四类；claims 以 evidence_locator 承载定位。
_LOCATOR_FIELDS = {
    "theorems": "locator",
    "empirical_findings": "locator",
    "claims": "evidence_locator",
    "metric_specs": "locator",
}


def _verdict(v, reading, evidence=None):
    return {"verdict": v, "reading": reading, "evidence": evidence}


def _iter_entries(extraction, section):
    """安全遍历某 section 的条目：tags 为单对象（视作一条），其余为列表。"""
    val = extraction.get(section)
    if val is None:
        return []
    if isinstance(val, list):
        return [(i, e) for i, e in enumerate(val) if isinstance(e, dict)]
    if isinstance(val, dict):
        return [(0, val)]
    return []


def check_canonical_ids(extraction: dict, vocab_terms: list) -> dict:
    """HR1：收集全部 canonical_id，不在词表者进 new_candidates（旁路准入）。

    收集面：methods.canonical_id / factors.canonical_id / models.target /
    assets_mentioned.resolved_id。存在 new_candidates -> FIX（reading 含清单）。
    """
    vocab = set(vocab_terms or [])
    sources = (
        ("methods", "canonical_id"),
        ("factors", "canonical_id"),
        ("models", "target"),
        ("assets_mentioned", "resolved_id"),
    )
    new_candidates = []
    checked = 0
    for section, field in sources:
        for idx, entry in _iter_entries(extraction, section):
            cid = entry.get(field)
            if cid is None:
                continue
            checked += 1
            if cid not in vocab:
                new_candidates.append(
                    {"section": section, "index": idx, "field": field, "id": cid})
    if new_candidates:
        return _verdict(
            "FIX",
            {"new_candidates": new_candidates,
             "message": "canonical_id 不在受控词表，须走 new_candidate 准入流程"},
            {"vocab_size": len(vocab), "ids_checked": checked})
    return _verdict("PASS", {"new_candidates": []},
                    {"vocab_size": len(vocab), "ids_checked": checked})


def check_locator_required(extraction: dict) -> dict:
    """HR2：theorems/empirical_findings/claims/metric_specs 逐条查 locator。

    缺失 -> FIX 且 eligible_for_e4=False；缺失率 > 0.5 -> REJECT；全齐 -> PASS。
    """
    missing = []
    total = 0
    for section, field in _LOCATOR_FIELDS.items():
        for idx, entry in _iter_entries(extraction, section):
            total += 1
            if not entry.get(field):
                missing.append({
                    "section": section, "index": idx, "field": field,
                    "name": entry.get("name") or entry.get("description"),
                })
    if total == 0:
        return _verdict("PASS", {"locator_missing": [], "missing_rate": 0.0},
                        {"locator_bearing": 0})
    rate = len(missing) / total
    if rate > 0.5:
        return _verdict(
            "REJECT",
            {"locator_missing": missing, "missing_rate": rate,
             "eligible_for_e4": False,
             "message": "locator 缺失率过高，整份隔离"},
            {"locator_bearing": total})
    if missing:
        return _verdict(
            "FIX",
            {"locator_missing": missing, "missing_rate": rate,
             "eligible_for_e4": False,
             "message": "locator_missing 不得进 E4"},
            {"locator_bearing": total})
    return _verdict("PASS", {"locator_missing": [], "missing_rate": 0.0},
                    {"locator_bearing": total})


def check_unknown_fields(extraction: dict, contract: dict = None) -> dict:
    """HR3：required 字段为 None 或缺失的条目须被列入 extraction.unknown_fields。

    条目声明标识 = ``"<section>:<index>"``（tags 单对象为 ``"tags:0"``）。
    存在「required 为 None/缺失却未声明 unknown」的条目 -> FIX，否则 PASS。
    """
    required_map = {}
    if contract and isinstance(contract.get("sections"), dict):
        for section, spec in contract["sections"].items():
            required_map[section] = spec.get("required_fields", [])
    else:
        required_map = _REQUIRED_MIRROR

    declared = set(extraction.get("unknown_fields") or [])
    undeclared = []
    for section, required in required_map.items():
        for idx, entry in _iter_entries(extraction, section):
            unknown = [f for f in required if entry.get(f) is None]
            if unknown and f"{section}:{idx}" not in declared:
                undeclared.append({
                    "section": section, "index": idx,
                    "unknown_required": unknown,
                    "declare_as": f"{section}:{idx}",
                })
    if undeclared:
        return _verdict(
            "FIX",
            {"undeclared_unknown": undeclared,
             "message": "required 为 None/缺失的条目须列入 unknown_fields（未知即未知）"},
            {"declared_count": len(declared)})
    return _verdict("PASS", {"undeclared_unknown": []},
                    {"declared_count": len(declared)})


def validate_extraction(extraction: dict, contract: dict) -> dict:
    """按契约校验七元组结构：顶层十二键存在 + 各 section 条目含 required 字段。

    结构完备 -> PASS，否则 FIX（reading 逐条缺失清单）。
    注：required 字段"存在但为 None"属 HR3 范畴，本件只查键是否存在。
    """
    issues = []
    top_keys = contract.get("top_level_keys", [])
    for key in top_keys:
        if key not in extraction:
            issues.append({"kind": "top_level_key", "key": key,
                           "message": "顶层键缺失"})
    sections = contract.get("sections", {})
    for section, spec in sections.items():
        required = spec.get("required_fields", [])
        for idx, entry in _iter_entries(extraction, section):
            missing = [f for f in required if f not in entry]
            if missing:
                issues.append({"kind": "required_field", "section": section,
                               "index": idx, "missing_fields": missing})
    if issues:
        return _verdict("FIX", {"issues": issues},
                        {"top_key_count": len(top_keys),
                         "section_count": len(sections)})
    return _verdict("PASS", {"issues": []},
                    {"top_key_count": len(top_keys),
                     "section_count": len(sections)})
