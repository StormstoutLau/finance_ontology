"""门禁骨架测试（B0-T03）：gates.json 登记形态 + G1-PIT 四检查 + run 子命令。

Run: python -m unittest discover knowledge_base/tests -v
"""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
QUALITY = ROOT / "knowledge_base" / "quality"
sys.path.insert(0, str(QUALITY))

import gatekeeper as gk  # noqa: E402

GATES = json.loads((QUALITY / "gates.json").read_text(encoding="utf-8"))


def by_id(gate_id):
    return next(g for g in GATES["gates"] if g["gate_id"] == gate_id)


def verdict_of(checks, name):
    return next(c for c in checks if c["check"] == name)


class TestGatesRegistry(unittest.TestCase):
    def test_seven_gates_only(self):
        self.assertEqual(GATES["version"], "0.1.0")
        self.assertEqual([g["gate_id"] for g in GATES["gates"]],
                         ["G0", "G1", "G1-PIT", "G2", "G3", "G4", "G5"])

    def test_five_keys_each(self):
        for g in GATES["gates"]:
            self.assertEqual(set(g), {"gate_id", "title", "criterion_ref", "params", "phase"})
            self.assertIsInstance(g["params"], dict)
            self.assertTrue(g["criterion_ref"].startswith("DESIGN §8.7"))

    def test_titles(self):
        self.assertEqual([g["title"] for g in GATES["gates"]],
                         ["注册门禁", "数据门禁", "时点门禁", "结构门禁",
                          "语义门禁", "验证门禁", "发布门禁"])

    def test_phase_dispatch(self):
        self.assertEqual([by_id(g)["phase"] for g in ("G0", "G1", "G1-PIT", "G2")],
                         ["B0"] * 4)
        self.assertEqual([by_id(g)["phase"] for g in ("G3", "G4", "G5")],
                         ["B2", "B4", "B6"])

    def test_g1_pit_params(self):
        self.assertEqual(by_id("G1-PIT")["params"], {"pit_sample": None})


class TestG1PitFourChecks(unittest.TestCase):
    def test_check1_as_of_missing_rejects(self):
        v = gk.pit_check_as_of({"revisable": False})
        self.assertEqual((v["verdict"], v["code"], v["blocking"]),
                         (gk.REJECT, "as_of_missing", True))

    def test_check1_lookahead_violation_rejects(self):
        v = gk.pit_check_as_of({"as_of": "2026-01-31", "known_at": "2026-03-01"})
        self.assertEqual((v["verdict"], v["code"]), (gk.REJECT, "lookahead_violation"))

    def test_check2_vintage_missing_is_fix_not_blocking(self):
        v = gk.pit_check_vintage({"as_of": "2026-06-30", "revisable": True})
        self.assertEqual((v["verdict"], v["code"], v["blocking"]),
                         (gk.FIX, "vintage_missing", False))

    def test_check3_implicit_latest_rejects(self):
        v = gk.pit_check_implicit_latest({"as_of": "2026-06-30", "implicit_latest": True})
        self.assertEqual((v["verdict"], v["code"], v["blocking"]),
                         (gk.REJECT, "implicit_latest", True))

    def test_check4_pit_sample_empty_passes(self):
        v = gk.pit_check_spot_sample(by_id("G1-PIT")["params"], records=None)
        self.assertEqual((v["verdict"], v["blocking"]), (gk.PASS, False))

    def test_full_pass_query(self):
        q = {"as_of": "2026-06-30", "known_at": "2026-06-01",
             "revisable": True, "vintage": "2026-Q2"}
        checks = gk.run_g1_pit_checks(q, by_id("G1-PIT")["params"])
        self.assertEqual([c["verdict"] for c in checks], [gk.PASS] * 4)

    def test_no_query_surface_passes(self):
        checks = gk.run_g1_pit_checks(None, by_id("G1-PIT")["params"])
        self.assertTrue(all(c["verdict"] == gk.PASS for c in checks))

    def test_gate_blocks_on_missing_as_of(self):
        result = gk.execute_gate(by_id("G1-PIT"), queries=[{}])
        self.assertFalse(result["passed"])
        self.assertEqual(result["reading"]["blocking"], 1)

    def test_gate_passes_with_fix_only(self):
        result = gk.execute_gate(by_id("G1-PIT"),
                                 queries=[{"as_of": "2026-06-30", "revisable": True}])
        self.assertTrue(result["passed"])
        self.assertEqual(result["reading"]["fix"], 1)

    def test_report_entry_shape(self):
        for r in gk.run_gates():
            self.assertEqual(set(r), {"gate_id", "passed", "reading", "evidence"})


class TestRunSubcommand(unittest.TestCase):
    def _run(self, *args):
        return subprocess.run([sys.executable, "knowledge_base/quality/gatekeeper.py", *args],
                              cwd=ROOT, capture_output=True, text=True)

    def test_run_empty_data_all_pass(self):
        with tempfile.TemporaryDirectory() as td:
            proc = self._run("run", "--report-out", str(Path(td) / "r.json"))
            self.assertEqual(proc.returncode, 0, proc.stderr)
            report = json.loads(proc.stdout)
            self.assertEqual(len(report), 7)
            self.assertTrue(all(g["passed"] for g in report))
            self.assertTrue((Path(td) / "r.json").is_file())

    def test_run_g1_pit_only_blocks_on_bad_query(self):
        with tempfile.TemporaryDirectory() as td:
            qf = Path(td) / "q.json"
            qf.write_text(json.dumps({"revisable": False}), encoding="utf-8")
            proc = self._run("run", "--gates", "G1-PIT", "--query-file", str(qf),
                             "--report-out", str(Path(td) / "r.json"))
            self.assertEqual(proc.returncode, 1, proc.stderr)
            report = json.loads(proc.stdout)
            self.assertEqual([g["gate_id"] for g in report], ["G1-PIT"])
            self.assertFalse(report[0]["passed"])

    def test_report_without_persisted_file_is_empty(self):
        with tempfile.TemporaryDirectory() as td:
            proc = self._run("report", "--report-out", str(Path(td) / "missing.json"))
            self.assertEqual(proc.returncode, 0, proc.stderr)
            self.assertEqual(json.loads(proc.stdout), [])

    def test_report_returns_last_run(self):
        with tempfile.TemporaryDirectory() as td:
            rp = Path(td) / "r.json"
            self._run("run", "--report-out", str(rp))
            proc = self._run("report", "--report-out", str(rp))
            self.assertEqual(proc.returncode, 0, proc.stderr)
            self.assertEqual(len(json.loads(proc.stdout)), 7)


class TestVerifyManifest(unittest.TestCase):
    def _release(self, td, digest_ok=True):
        rdir = Path(td) / "0.1.0-empty"
        (rdir / "ontology").mkdir(parents=True)
        f = rdir / "ontology" / "records.json"
        f.write_text("{}", encoding="utf-8")
        manifest = {"release_version": "0.1.0-empty",
                    "contents": [{"path": "ontology/records.json",
                                  "sha256": gk.sha256_file(f) if digest_ok else "0" * 64}]}
        (rdir / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
        return rdir

    def test_checksum_match_passes(self):
        with tempfile.TemporaryDirectory() as td:
            report = gk.verify_manifest(self._release(td))
            self.assertTrue(all(r["passed"] for r in report), report)
            self.assertEqual([r["gate_id"] for r in report], ["verify-manifest", "G1-PIT"])

    def test_checksum_mismatch_blocks(self):
        with tempfile.TemporaryDirectory() as td:
            report = gk.verify_manifest(self._release(td, digest_ok=False))
            self.assertFalse(report[0]["passed"])
            self.assertEqual(report[0]["reading"]["mismatch"], 1)

    def test_missing_manifest_blocks(self):
        with tempfile.TemporaryDirectory() as td:
            report = gk.verify_manifest(td)
            self.assertFalse(report[0]["passed"])


if __name__ == "__main__":
    unittest.main()
