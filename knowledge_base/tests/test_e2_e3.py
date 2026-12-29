"""E2 角色化 + E3 契约/三硬规则校验器测试（B1-T03，unittest 纯标准库）。

Run: python -m unittest discover knowledge_base/tests -v
"""
import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "knowledge_base" / "pipeline"))

import e2_roler  # noqa: E402
import e3_contract_check  # noqa: E402

CONTRACT_PATH = ROOT / "knowledge_base" / "extraction" / "contract_v2.json"


def load_contract():
    with open(CONTRACT_PATH, encoding="utf-8") as fh:
        return json.load(fh)


def full_extraction():
    """结构完备的七元组样例（validate_extraction 应判 PASS）。"""
    return {
        "doc_id": "fin:paper:doi:10.2307/2328115",
        "extraction_version": "paper_structured/v2",
        "methods": [{"name": "Heston", "canonical_id": "fin:method:en:heston_model",
                     "family": "随机波动率"}],
        "theorems": [{"name": "闭式解", "locator": "p.1087 Thm.3"}],
        "models": [{"name": "SABR", "relation_to": "generalizes",
                    "target": "fin:method:en:heston_model"}],
        "datasets": [{"name": "OptionMetrics"}],
        "empirical_findings": [{"description": "SABR 优于 Heston",
                                "locator": "p.1094 Table 7"}],
        "claims": [{"statement": "SABR outperforms", "claim_type": "empirical",
                    "subject": "SABR", "predicate": "outperforms",
                    "evidence_locator": "p.1094 Table 7"}],
        "metric_specs": [{"name": "已实现波动率", "formula": "sqrt(mean(r^2))",
                          "locator": "p.1097 Eq.(12)"}],
        "factors": [{"name": "规模因子", "family": "Fama-French"}],
        "assets_mentioned": [{"raw": "S&P 500", "resolved_id": "fin:asset:us:SPX",
                              "confidence": 0.99}],
        "tags": {"topic_path": ["04_Asset_Pricing"], "evidence_grade": "L2"},
    }


class ClassifyRoleTest(unittest.TestCase):
    def test_abstract(self):
        self.assertEqual(e2_roler.classify_role("Abstract"), "abstract")
        self.assertEqual(e2_roler.classify_role("摘要"), "abstract")

    def test_methods(self):
        self.assertEqual(e2_roler.classify_role("2. Methodology"), "methods")
        self.assertEqual(e2_roler.classify_role("Model Setup"), "methods")
        self.assertEqual(e2_roler.classify_role("研究方法"), "methods")

    def test_experiments(self):
        self.assertEqual(e2_roler.classify_role("Empirical Results"), "experiments")
        self.assertEqual(e2_roler.classify_role("实证分析"), "experiments")

    def test_conclusion(self):
        self.assertEqual(e2_roler.classify_role("Conclusion"), "conclusion")
        self.assertEqual(e2_roler.classify_role("结论"), "conclusion")

    def test_appendix(self):
        self.assertEqual(e2_roler.classify_role("Appendix A"), "appendix")
        self.assertEqual(e2_roler.classify_role("附录"), "appendix")

    def test_reference(self):
        self.assertEqual(e2_roler.classify_role("References"), "reference")
        self.assertEqual(e2_roler.classify_role("参考文献"), "reference")

    def test_table_fig(self):
        self.assertEqual(e2_roler.classify_role("Table 3"), "table_fig")
        self.assertEqual(e2_roler.classify_role("Figure 1"), "table_fig")
        self.assertEqual(e2_roler.classify_role("描述性统计表"), "table_fig")

    def test_other_fallback(self):
        self.assertEqual(e2_roler.classify_role("Introduction"), "other")
        self.assertEqual(e2_roler.classify_role(""), "other")


class AnnotateRolesTest(unittest.TestCase):
    def test_adds_role_without_mutating_input(self):
        chunks = [
            {"chunk_id": "c-1", "locator": {"section": "Methodology"},
             "headings_path": ["Methodology"]},
            {"chunk_id": "c-2", "locator": {"section": None},
             "headings_path": ["Intro", "Empirical Results"]},
            {"chunk_id": "c-3", "locator": {"section": None}, "headings_path": []},
        ]
        snapshot = copy.deepcopy(chunks)
        out = e2_roler.annotate_roles(chunks)
        self.assertEqual([c["role"] for c in out],
                         ["methods", "experiments", "other"])
        # 入参未被修改（纯函数）
        self.assertEqual(chunks, snapshot)
        self.assertTrue(all("role" not in c for c in chunks))
        # 返回新列表、新对象
        self.assertIsNot(out, chunks)
        self.assertIsNot(out[0], chunks[0])


class CheckCanonicalIdsTest(unittest.TestCase):
    def test_empty_vocab_all_new_candidates_fix(self):
        ext = full_extraction()
        out = e3_contract_check.check_canonical_ids(ext, [])
        self.assertEqual(out["verdict"], "FIX")
        ids = {c["id"] for c in out["reading"]["new_candidates"]}
        self.assertIn("fin:method:en:heston_model", ids)
        self.assertIn("fin:asset:us:SPX", ids)

    def test_vocab_contains_all_pass(self):
        ext = full_extraction()
        vocab = ["fin:method:en:heston_model", "fin:asset:us:SPX"]
        out = e3_contract_check.check_canonical_ids(ext, vocab)
        self.assertEqual(out["verdict"], "PASS")
        self.assertEqual(out["reading"]["new_candidates"], [])


class CheckLocatorRequiredTest(unittest.TestCase):
    def test_all_present_pass(self):
        out = e3_contract_check.check_locator_required(full_extraction())
        self.assertEqual(out["verdict"], "PASS")

    def test_missing_fix_not_eligible(self):
        ext = full_extraction()
        # 两条 theorems，一条缺 locator -> 缺失率 0.5（不 > 0.5）-> FIX
        ext["theorems"] = [
            {"name": "T1", "locator": "p.1"},
            {"name": "T2", "locator": None},
        ]
        out = e3_contract_check.check_locator_required(ext)
        self.assertEqual(out["verdict"], "FIX")
        self.assertFalse(out["reading"]["eligible_for_e4"])

    def test_high_missing_rate_reject(self):
        ext = full_extraction()
        # 清空其余 locator 承载类，仅留一条缺 locator 的 theorem -> 缺失率 1.0
        ext["theorems"] = [{"name": "T1", "locator": None}]
        ext["empirical_findings"] = []
        ext["claims"] = []
        ext["metric_specs"] = []
        out = e3_contract_check.check_locator_required(ext)
        self.assertEqual(out["verdict"], "REJECT")
        self.assertFalse(out["reading"]["eligible_for_e4"])


class CheckUnknownFieldsTest(unittest.TestCase):
    def test_declared_pass(self):
        ext = full_extraction()
        ext["methods"][0]["canonical_id"] = None
        ext["unknown_fields"] = ["methods:0"]
        out = e3_contract_check.check_unknown_fields(ext)
        self.assertEqual(out["verdict"], "PASS")

    def test_undeclared_fix(self):
        ext = full_extraction()
        ext["methods"][0]["canonical_id"] = None  # 未声明 unknown
        out = e3_contract_check.check_unknown_fields(ext)
        self.assertEqual(out["verdict"], "FIX")
        self.assertEqual(out["reading"]["undeclared_unknown"][0]["declare_as"],
                         "methods:0")


class ValidateExtractionTest(unittest.TestCase):
    def test_complete_pass(self):
        out = e3_contract_check.validate_extraction(full_extraction(),
                                                    load_contract())
        self.assertEqual(out["verdict"], "PASS")

    def test_missing_top_key_fix(self):
        ext = full_extraction()
        del ext["factors"]
        out = e3_contract_check.validate_extraction(ext, load_contract())
        self.assertEqual(out["verdict"], "FIX")
        self.assertTrue(any(i.get("key") == "factors" for i in out["reading"]["issues"]))

    def test_missing_required_field_fix(self):
        ext = full_extraction()
        del ext["methods"][0]["family"]
        out = e3_contract_check.validate_extraction(ext, load_contract())
        self.assertEqual(out["verdict"], "FIX")


class ContractFileTest(unittest.TestCase):
    def test_twelve_top_level_keys(self):
        contract = load_contract()
        self.assertEqual(contract["contract_version"], "paper_structured/v2")
        self.assertEqual(len(contract["top_level_keys"]), 12)
        self.assertEqual(set(contract["top_level_keys"]), {
            "doc_id", "extraction_version", "methods", "theorems", "models",
            "datasets", "empirical_findings", "claims", "metric_specs",
            "factors", "assets_mentioned", "tags"})

    def test_sections_cover_ten_categories(self):
        sections = load_contract()["sections"]
        self.assertEqual(len(sections), 10)
        for name in ("methods", "theorems", "models", "datasets",
                     "empirical_findings", "claims", "metric_specs", "factors",
                     "assets_mentioned", "tags"):
            self.assertIn(name, sections)
            self.assertIn("required_fields", sections[name])

    def test_hard_rules_declared(self):
        hard = load_contract()["hard_rules"]
        self.assertEqual(len(hard["rules"]), 3)
        self.assertIn("DESIGN", hard["source"])


if __name__ == "__main__":
    unittest.main()
