"""B0 records / registry schema tests (B0-T01, 2026-12-28).

Run: python -m unittest discover knowledge_base/tests -v
"""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

RECORD_TYPES = {"Document", "Chunk", "Table", "EntityRecord", "Series", "ProvenanceRecord"}
TIME_FIELDS = ("valid_from", "valid_to", "known_at")


class TestRecordsSchema(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc = json.loads(
            (ROOT / "knowledge_base/ontology/schema/records.json").read_text(encoding="utf-8"))

    def test_six_record_types(self):
        self.assertEqual(set(self.doc["record_types"]), RECORD_TYPES)
        self.assertEqual(set(self.doc["$defs"].keys()), RECORD_TYPES)

    def test_time_fields_on_every_record(self):
        for t, d in self.doc["$defs"].items():
            for tf in TIME_FIELDS:
                self.assertIn(tf, d["properties"], (t, tf))

    def test_valid_to_nullable(self):
        for t, d in self.doc["$defs"].items():
            self.assertIn("null", d["properties"]["valid_to"]["type"], t)

    def test_two_invariants(self):
        inv = self.doc["invariants"]
        self.assertEqual(len(inv), 2)
        exprs = " ".join(i["expr"] for i in inv)
        self.assertIn("as_of", exprs)
        self.assertIn("valid_from", exprs)


class TestSourceRegistry(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = json.loads(
            (ROOT / "knowledge_base/registry/source_registry.schema.json").read_text(encoding="utf-8"))
        cls.registry = json.loads(
            (ROOT / "knowledge_base/registry/source_registry.json").read_text(encoding="utf-8"))

    def _find_source_def(self):
        found = []

        def walk(node):
            if isinstance(node, dict):
                if "source_id" in node:
                    found.append(node)
                for v in node.values():
                    walk(v)
            elif isinstance(node, list):
                for v in node:
                    walk(v)

        walk(self.schema)
        self.assertTrue(found, "no source definition in schema")
        return found[0]

    def test_seven_fields(self):
        src = self._find_source_def()
        self.assertEqual(
            set(src.keys()),
            {"source_id", "tier", "odcs_contract", "sensitivity",
             "publish_rights", "pit_semantics", "health"})

    def test_enums(self):
        src = self._find_source_def()
        self.assertEqual(set(src["tier"]["enum"]), {"S1", "S2", "S3", "S4"})
        self.assertEqual(set(src["sensitivity"]["enum"]),
                         {"public", "internal", "restricted"})
        self.assertEqual(set(src["publish_rights"]["enum"]),
                         {"derived-ok", "internal-only", "restricted"})

    def test_odcs_contract_nullable(self):
        src = self._find_source_def()
        self.assertIn("null", src["odcs_contract"]["type"])

    def test_registry_has_s1_paper_source(self):
        """B1 首源：S1-001（Paper_Organized_v2 全集）已登记。"""
        self.assertEqual(len(self.registry["sources"]), 1)
        self.assertEqual(self.registry["sources"][0]["source_id"], "S1-001")
        self.assertIn("version", self.registry)


if __name__ == "__main__":
    unittest.main()
