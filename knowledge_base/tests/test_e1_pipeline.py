"""E1 转换与质检层测试（B1-T02）：chunker / quality / loader 纯函数件。

Run: python -m unittest discover knowledge_base/tests -v
"""
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "knowledge_base" / "pipeline"))

import e1_chunker  # noqa: E402
import e1_loader  # noqa: E402
import e1_quality  # noqa: E402

# 任务卡约定的输入形态（GROBID/MinerU 规范化中间态）
SAMPLE_MD = """## Page 3
# 2. Methodology
## 2.1 Model Setup
We use the Heston model, see Equation (1).
$$ E[dW_t] = 0 \\tag{1} $$
[TABLE t3: caption="Descriptive statistics"]
| Variable | Mean | Std |
|---|---|---|
| ret | 0.001 | 0.02 |
[/TABLE]
"""


def chunk_of(result, ctype):
    return next(c for c in result["chunks"] if c["chunk_type"] == ctype)


class ChunkerTest(unittest.TestCase):
    def test_returns_three_keys(self):
        out = e1_chunker.chunk_markdown(SAMPLE_MD)
        self.assertEqual(set(out), {"chunks", "locator_missing", "page_count"})
        self.assertEqual(out["page_count"], 1)

    def test_paragraph_conversion(self):
        out = e1_chunker.chunk_markdown(SAMPLE_MD, doc_id="d1")
        p = chunk_of(out, "paragraph")
        self.assertEqual(p["text"], "We use the Heston model, see Equation (1).")
        self.assertEqual(p["locator"]["page"], 3)
        self.assertEqual(p["locator"]["section"], "2.1 Model Setup")
        self.assertEqual(p["headings_path"], ["2. Methodology", "2.1 Model Setup"])
        self.assertEqual(p["doc_id"], "d1")
        self.assertTrue(p["chunk_id"].startswith("d1-"))
        self.assertEqual(p["tokens"], len(p["text"]))

    def test_chunk_id_default_prefix(self):
        out = e1_chunker.chunk_markdown(SAMPLE_MD)
        self.assertTrue(all(c["chunk_id"].startswith("c-") for c in out["chunks"]))
        self.assertIsNone(out["chunks"][0]["doc_id"])

    def test_formula_block_tag_extraction(self):
        out = e1_chunker.chunk_markdown(SAMPLE_MD)
        f = chunk_of(out, "formula")
        self.assertEqual(f["locator"]["formula_id"], "1")
        self.assertIsNone(f["locator"]["table_id"])
        self.assertIn("dW_t", f["text"])

    def test_table_block_id_extraction(self):
        out = e1_chunker.chunk_markdown(SAMPLE_MD)
        t = chunk_of(out, "table")
        self.assertEqual(t["locator"]["table_id"], "t3")
        self.assertIn("| ret | 0.001 | 0.02 |", t["text"])
        self.assertIn("[/TABLE]", t["text"])

    def test_no_page_anchor_goes_to_locator_missing(self):
        md = "# Intro\nSome text before any page marker.\n"
        out = e1_chunker.chunk_markdown(md)
        self.assertEqual(out["page_count"], 0)
        self.assertEqual(len(out["locator_missing"]), 2)  # section + paragraph
        self.assertEqual(len(out["chunks"]), 2)  # chunk 仍生成，不静默丢弃
        for c in out["locator_missing"]:
            self.assertIsNone(c["locator"]["page"])

    def test_multi_page_boundary_switch(self):
        md = "## Page 1\nfirst para\n\n## Page 2\nsecond para\n"
        out = e1_chunker.chunk_markdown(md)
        paras = [c for c in out["chunks"] if c["chunk_type"] == "paragraph"]
        self.assertEqual([c["locator"]["page"] for c in paras], [1, 2])
        self.assertEqual(out["page_count"], 2)
        self.assertEqual(out["locator_missing"], [])


class QualityTest(unittest.TestCase):
    def _chunks(self, pages):
        return [{"chunk_id": f"c-{i}", "locator": {"page": p}}
                for i, p in enumerate(pages)]

    def test_page_anchor_pass(self):
        v = e1_quality.check_page_anchor(self._chunks([1, 2, 3]))
        self.assertEqual(v["verdict"], "PASS")

    def test_page_anchor_fix(self):
        v = e1_quality.check_page_anchor(self._chunks([1, None, 3]))
        self.assertEqual(v["verdict"], "FIX")
        self.assertEqual(v["reading"]["missing"], ["c-1"])

    def test_page_anchor_reject(self):
        v = e1_quality.check_page_anchor(self._chunks([None, None]))
        self.assertEqual(v["verdict"], "REJECT")

    def test_formula_refs_dangling_fix(self):
        chunks = [{"chunk_type": "paragraph", "locator": {},
                   "text": "By Equation (7) and Thm. 2."}]
        v = e1_quality.check_formula_refs(chunks)
        self.assertEqual(v["verdict"], "FIX")
        self.assertEqual(v["reading"]["dangling"], ["2", "7"])

    def test_formula_refs_resolved_pass(self):
        chunks = [
            {"chunk_type": "paragraph", "locator": {},
             "text": "see Equation (1) and 定理 3."},
            {"chunk_type": "formula", "locator": {"formula_id": "1"}, "text": "$$x$$"},
            {"chunk_type": "formula", "locator": {"formula_id": "3"}, "text": "$$y$$"},
        ]
        v = e1_quality.check_formula_refs(chunks)
        self.assertEqual(v["verdict"], "PASS")

    def test_formula_refs_none_pass(self):
        v = e1_quality.check_formula_refs(
            [{"chunk_type": "paragraph", "locator": {}, "text": "plain text"}])
        self.assertEqual(v["verdict"], "PASS")

    def test_table_raw_pass(self):
        v = e1_quality.check_table_raw({"rows": [["ret", "0.001"], ["n", "120"]]})
        self.assertEqual(v["verdict"], "PASS")

    def test_table_raw_fix_non_string(self):
        v = e1_quality.check_table_raw({"rows": [["ret", 0.001]]})
        self.assertEqual(v["verdict"], "FIX")
        self.assertEqual(v["reading"]["offenders"][0]["col"], 1)

    def test_record_failure_pure(self):
        original = [{"doc_id": "old"}]
        snapshot = json.dumps(original)
        new = e1_quality.record_failure("d1", "grobid timeout", original)
        self.assertEqual(json.dumps(original), snapshot)  # 入参不改动
        self.assertEqual(len(new), 2)
        entry = new[-1]
        self.assertEqual(entry["doc_id"], "d1")
        self.assertEqual(entry["reason"], "grobid timeout")
        self.assertIsNone(entry["ts"])


class LoaderTest(unittest.TestCase):
    DOC = {
        "doc_id": "fin:paper:doi:10.1234/x", "source_id": "S1-001",
        "title": "A Paper", "authors": ["Ann", "Bo"], "year": 2024,
        "venue": "JF", "identifiers": {"doi": "10.1234/x"}, "lang": "en",
        "pages": ["1-20"], "content_hash": "sha256:abc", "license": "cc-by",
        "sensitivity": "restricted", "publish_rights": "internal-only",
        "valid_from": "2024-01-01T00:00:00+00:00", "valid_to": None,
        "known_at": "2024-01-01T00:00:00+00:00",
    }

    def test_document_sql_shape(self):
        sql, params = e1_loader.build_insert_document_sql(self.DOC)
        self.assertIn("INSERT INTO document", sql)
        self.assertIn("ON CONFLICT DO NOTHING", sql)
        self.assertIn("doc_id, source_id, title, authors, year, venue", sql)
        self.assertEqual(len(params), 16)

    def test_document_jsonb_serialized(self):
        _, params = e1_loader.build_insert_document_sql(self.DOC)
        authors, identifiers, pages = params[3], params[6], params[8]
        for v in (authors, identifiers, pages):
            self.assertIsInstance(v, str)
        self.assertEqual(json.loads(authors), ["Ann", "Bo"])
        self.assertEqual(json.loads(identifiers), {"doi": "10.1234/x"})

    def test_chunks_sql_batch(self):
        chunks = e1_chunker.chunk_markdown(SAMPLE_MD, doc_id="d1")["chunks"]
        sql, params = e1_loader.build_insert_chunks_sql(chunks)
        self.assertIn("INSERT INTO chunk", sql)
        self.assertIn("ON CONFLICT DO NOTHING", sql)
        self.assertEqual(sql.count("%s"), 7 * len(chunks))
        self.assertEqual(len(params), 7 * len(chunks))

    def test_chunks_jsonb_serialized(self):
        chunks = e1_chunker.chunk_markdown(SAMPLE_MD, doc_id="d1")["chunks"]
        _, params = e1_loader.build_insert_chunks_sql(chunks)
        for i in range(len(chunks)):
            locator, headings = params[i * 7 + 3], params[i * 7 + 6]
            self.assertIsInstance(locator, str)
            self.assertIsInstance(headings, str)
            self.assertEqual(json.loads(locator), chunks[i]["locator"])
            self.assertEqual(json.loads(headings), chunks[i]["headings_path"])

    def test_idempotent_same_input(self):
        s1, p1 = e1_loader.build_insert_document_sql(self.DOC)
        s2, p2 = e1_loader.build_insert_document_sql(self.DOC)
        self.assertEqual((s1, p1), (s2, p2))
        chunks = e1_chunker.chunk_markdown(SAMPLE_MD, doc_id="d1")["chunks"]
        c1 = e1_loader.build_insert_chunks_sql(chunks)
        c2 = e1_loader.build_insert_chunks_sql(chunks)
        self.assertEqual(c1, c2)


if __name__ == "__main__":
    unittest.main()
