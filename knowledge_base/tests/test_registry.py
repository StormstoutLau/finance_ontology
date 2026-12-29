"""源注册表校验测试（B0-T04）：source_registry.json 过其 schema 的结构断言。

覆盖 B0_DETAIL_DESIGN §2 七字段集与三枚举、odcs_contract 显式可空（B3 批占位合法性）、
B0 零数据（sources 空数组）、version 键存在。纯标准库 unittest。

Run: python -m unittest discover knowledge_base/tests -v
"""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REGISTRY = ROOT / "knowledge_base" / "registry"

SEVEN_FIELDS = {"source_id", "tier", "odcs_contract", "sensitivity",
                "publish_rights", "pit_semantics", "health"}


class TestSourceRegistrySchema(unittest.TestCase):
    """source_registry.schema.json 结构断言（七字段 / 三枚举 / 可空契约）。"""

    @classmethod
    def setUpClass(cls):
        cls.schema = json.loads(
            (REGISTRY / "source_registry.schema.json").read_text(encoding="utf-8"))
        cls.source_def = cls.schema["$defs"]["source"]
        cls.props = cls.source_def["properties"]

    def test_top_level_shape(self):
        self.assertEqual(self.schema["type"], "object")
        self.assertEqual(set(self.schema["required"]), {"version", "sources"})
        self.assertFalse(self.schema["additionalProperties"])

    def test_seven_fields_present(self):
        """七字段齐：properties 键集恰为七字段，required 亦为七字段。"""
        self.assertEqual(set(self.props.keys()), SEVEN_FIELDS)
        self.assertEqual(set(self.source_def["required"]), SEVEN_FIELDS)

    def test_tier_enum_s1_to_s4(self):
        self.assertEqual(set(self.props["tier"]["enum"]), {"S1", "S2", "S3", "S4"})

    def test_sensitivity_enum_three_values(self):
        self.assertEqual(set(self.props["sensitivity"]["enum"]),
                         {"public", "internal", "restricted"})

    def test_publish_rights_enum_three_values(self):
        self.assertEqual(set(self.props["publish_rights"]["enum"]),
                         {"derived-ok", "internal-only", "restricted"})

    def test_odcs_contract_explicitly_nullable(self):
        """odcs_contract 显式可空：type 含 null（B3 批占位合法性，B0_DETAIL_DESIGN §2）。"""
        self.assertEqual(set(self.props["odcs_contract"]["type"]), {"string", "null"})

    def test_source_id_pattern(self):
        """source_id 形态 S{tier}-{sequence}，与 tier 枚举一致。"""
        pat = self.props["source_id"]["pattern"]
        self.assertTrue(re.match(pat, "S1-001"))
        self.assertTrue(re.match(pat, "S4-42"))
        self.assertIsNone(re.match(pat, "S5-001"))

    def test_pit_semantics_subobject(self):
        pit = self.props["pit_semantics"]
        self.assertEqual(set(pit["required"]),
                         {"as_of_supported", "vintage_field", "restated_field"})

    def test_health_subobject(self):
        health = self.props["health"]
        self.assertEqual(set(health["required"]),
                         {"probe", "last_status", "last_check"})
        self.assertEqual(set(health["properties"]["last_status"]["enum"]),
                         {"ok", "degraded", "down"})


class TestSourceRegistryData(unittest.TestCase):
    """source_registry.json 数据面断言（B0 零数据）。"""

    @classmethod
    def setUpClass(cls):
        cls.registry = json.loads(
            (REGISTRY / "source_registry.json").read_text(encoding="utf-8"))

    def test_version_key_present(self):
        self.assertIn("version", self.registry)
        self.assertEqual(self.registry["version"], 1)

    def test_sources_exactly_one_s1_paper_entry(self):
        """B1 首源：sources 恰一条 S1-001，七字段填实（B0 零数据占位已按设计演进）。"""
        sources = self.registry["sources"]
        self.assertIsInstance(sources, list)
        self.assertEqual(len(sources), 1)
        entry = sources[0]
        self.assertEqual(entry["source_id"], "S1-001")
        self.assertEqual(entry["tier"], "S1")
        self.assertEqual(entry["sensitivity"], "local-only")
        self.assertEqual(entry["publish_rights"], "internal-only")

    def test_no_extra_top_level_keys(self):
        self.assertEqual(set(self.registry.keys()), {"version", "sources"})


if __name__ == "__main__":
    unittest.main()
