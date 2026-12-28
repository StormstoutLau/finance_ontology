"""版本线与 manifest 校验测试（B0-T04）：lines.json 四线形态 + release manifest 复算。

覆盖 B0_DETAIL_DESIGN §4/§5/§9：lines.json 四键结构、release_version 首赋值（M-0）、
gatekeeper.verify_manifest 对 0.1.0-empty 复算全过、checksum.sha256 与 manifest 实算一致、
release 九件快照与原位文件逐件哈希一致（防快照漂移）。纯标准库 unittest。

Run: python -m unittest discover knowledge_base/tests -v
"""
import hashlib
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
KB = ROOT / "knowledge_base"
QUALITY = KB / "quality"
sys.path.insert(0, str(QUALITY))

import gatekeeper as gk  # noqa: E402

LINES = KB / "versioning" / "lines.json"
RELEASE = KB / "versioning" / "releases" / "0.1.0-empty"

# 九件快照相对路径（与 B0-T04 产物结构 ② 一致）
SNAPSHOT_PATHS = [
    "ontology/schema/records.json",
    "registry/source_registry.json",
    "registry/source_registry.schema.json",
    "rules/vocab.json",
    "rules/quotas.json",
    "rules/disambiguation.json",
    "quality/gates.json",
    "versioning/lines.json",
    "manifest.schema.json",
]

FOUR_LINES = {"ontology_version", "snapshot_id", "pipeline_run_id", "release_version"}


class TestLinesJson(unittest.TestCase):
    """四版本线骨架结构（B0_DETAIL_DESIGN §4）。"""

    @classmethod
    def setUpClass(cls):
        cls.doc = json.loads(LINES.read_text(encoding="utf-8"))

    def test_four_keys(self):
        self.assertEqual(set(self.doc.keys()), FOUR_LINES)

    def test_each_line_shape(self):
        for k in FOUR_LINES:
            self.assertEqual(set(self.doc[k].keys()), {"current", "history"}, k)
            self.assertIsInstance(self.doc[k]["history"], list, k)

    def test_release_version_first_assignment(self):
        """release_version 首赋值形态：current 与 history 单条一致（M-0 物化）。"""
        rv = self.doc["release_version"]
        self.assertEqual(rv["current"], "0.1.0-empty")
        self.assertEqual(len(rv["history"]), 1)
        entry = rv["history"][0]
        self.assertEqual(entry["value"], rv["current"])
        self.assertEqual(entry["ts"], "2026-12-28")
        self.assertIn("reason", entry)

    def test_other_lines_untouched(self):
        """其余三线一字不动：ontology_version=0.1.0，snapshot/pipeline 仍 null。"""
        self.assertEqual(self.doc["ontology_version"]["current"], "0.1.0")
        self.assertIsNone(self.doc["snapshot_id"]["current"])
        self.assertIsNone(self.doc["pipeline_run_id"]["current"])


class TestReleaseManifest(unittest.TestCase):
    """release manifest 结构与 checksum 复算（B0_DETAIL_DESIGN §5/§9）。"""

    @classmethod
    def setUpClass(cls):
        cls.manifest = json.loads((RELEASE / "manifest.json").read_text(encoding="utf-8"))

    def test_seven_top_level_keys(self):
        self.assertEqual(
            set(self.manifest.keys()),
            {"release_version", "ontology_version", "contents", "pipeline",
             "gates", "created_at", "tool_versions"})

    def test_release_and_ontology_version(self):
        self.assertEqual(self.manifest["release_version"], "0.1.0-empty")
        self.assertEqual(self.manifest["ontology_version"], "0.1.0")

    def test_pipeline_null_empty_graph(self):
        """B0 空图谱：pipeline = null（预期形态，不编造管线指纹）。"""
        self.assertIsNone(self.manifest["pipeline"])

    def test_contents_exactly_nine(self):
        contents = self.manifest["contents"]
        self.assertEqual(len(contents), 9)
        self.assertEqual([c["path"] for c in contents], SNAPSHOT_PATHS)
        for c in contents:
            self.assertEqual(set(c.keys()), {"path", "sha256"})
            self.assertEqual(len(c["sha256"]), 64)
            self.assertEqual(c["sha256"], c["sha256"].lower())

    def test_gates_exactly_seven(self):
        gates = self.manifest["gates"]
        self.assertEqual(set(gates.keys()),
                         {"G0", "G1", "G1-PIT", "G2", "G3", "G4", "G5"})
        for gid, g in gates.items():
            self.assertEqual(set(g.keys()), {"passed", "reading"}, gid)
            self.assertIsInstance(g["passed"], bool, gid)

    def test_tool_versions(self):
        tv = self.manifest["tool_versions"]
        self.assertEqual(set(tv.keys()), {"python", "gatekeeper"})
        self.assertEqual(tv["gatekeeper"], "0.1.0")
        self.assertTrue(tv["python"].startswith("Python "))

    def test_created_at_iso8601(self):
        from datetime import datetime
        datetime.fromisoformat(self.manifest["created_at"])

    def test_verify_manifest_all_pass(self):
        """gatekeeper.verify_manifest 对 release 目录复算全过。"""
        results = gk.verify_manifest(RELEASE)
        self.assertTrue(results, "verify_manifest returned empty")
        for r in results:
            self.assertTrue(r["passed"], r)

    def test_checksum_matches_manifest_hash(self):
        """checksum.sha256 = manifest.json 实算 SHA-256（单行小写十六进制）。"""
        actual = gk.sha256_file(RELEASE / "manifest.json")
        recorded = (RELEASE / "checksum.sha256").read_text(encoding="utf-8").strip()
        self.assertEqual(recorded, actual)
        self.assertEqual(len(recorded), 64)
        self.assertEqual(recorded, recorded.lower())

    def test_snapshot_files_match_manifest(self):
        """九件快照与 manifest contents 声明的哈希逐件一致（快照 = 发布时刻冻结态）。

        快照不对照 knowledge_base/ 原位活文件：原位随后续批次演进（首发后即发生——
        lines.json history 追加微调留痕），release 目录是不可变发布快照，其一致性锚
        是 manifest 声明（B0-T04 用例初版误以原位为锚，M7 样本 52 修正）。
        """
        by_path = {c["path"]: c["sha256"] for c in self.manifest["contents"]}
        self.assertEqual(set(by_path), set(SNAPSHOT_PATHS))
        for rel in SNAPSHOT_PATHS:
            snap = RELEASE / rel
            self.assertTrue(snap.is_file(), str(snap))
            self.assertEqual(gk.sha256_file(snap), by_path[rel], rel)


if __name__ == "__main__":
    unittest.main()
