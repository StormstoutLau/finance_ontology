#!/usr/bin/env python3
"""门禁执行入口（B0-T03）。

判据真值源 = spec/finance2kg-knowledge-engineering/DESIGN.md §8.7 门禁表（本文件不复制判据文本，
仅按 gates.json 登记的 criterion_ref 执行）；执行参数与 phase 分派依据 docs/B0_DETAIL_DESIGN.md §6/§7。

调用形态（从仓根 cwd，路径相对仓根）：
    python knowledge_base/quality/gatekeeper.py run [--gates id[,id]]
    python knowledge_base/quality/gatekeeper.py verify-manifest <release_dir>
    python knowledge_base/quality/gatekeeper.py report

退出码：0 = 全过 / 1 = 有阻断。纯标准库，Python 3.10+。
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from datetime import datetime
from pathlib import Path

# ---------------------------------------------------------------- 路径常量
HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parents[1]
GATES_PATH = HERE / "gates.json"
REPORT_PATH = HERE / "gate_report.json"

# 判决三值（DESIGN §8.7 判决语义统一）
PASS = "PASS"
FIX = "FIX"
REJECT = "REJECT"


def load_gates(path: Path | None = None) -> dict:
    """读取 gates.json（门禁定义登记）。"""
    p = Path(path) if path else GATES_PATH
    return json.loads(p.read_text(encoding="utf-8"))


def _parse_dt(value):
    """宽松时间解析：datetime 原样返回；ISO-8601 字符串转 datetime；null 返回 None。"""
    if value is None:
        return None
    if isinstance(value, datetime):
        return value
    if isinstance(value, str):
        text = value.strip()
        if text.endswith("Z"):
            text = text[:-1] + "+00:00"
        return datetime.fromisoformat(text)
    raise TypeError(f"unsupported datetime value: {value!r}")


# ------------------------------------------------- 两不变式（DESIGN §9.5 注记项）
def check_known_at_before_as_of(known_at, as_of) -> bool:
    """先知后查：known_at <= as_of。违例返回 False。"""
    k, a = _parse_dt(known_at), _parse_dt(as_of)
    if k is None or a is None:
        return False
    return k <= a


def check_valid_interval(valid_from, valid_to) -> bool:
    """区间自洽：valid_from <= valid_to；valid_to 为 null = 现行有效（不判违例）。"""
    f, t = _parse_dt(valid_from), _parse_dt(valid_to)
    if f is None:
        return False
    if t is None:
        return True
    return f <= t


# ------------------------------------------------------------- G1-PIT 四检查
def pit_check_as_of(query: dict) -> dict:
    """① 事实类查询未声明 as_of → REJECT(as_of_missing)（阻断）。

    附带不变式：as_of 齐备时 known_at <= as_of（先知后查），违例 → REJECT(lookahead_violation)。
    """
    if not query or query.get("as_of") in (None, ""):
        return {"verdict": REJECT, "code": "as_of_missing", "blocking": True}
    if query.get("known_at") not in (None, ""):
        if not check_known_at_before_as_of(query["known_at"], query["as_of"]):
            return {"verdict": REJECT, "code": "lookahead_violation", "blocking": True}
    return {"verdict": PASS, "code": "as_of_bound", "blocking": False}


def pit_check_vintage(query: dict) -> dict:
    """② 可修订字段缺 vintage → FIX(vintage_missing)（不阻断、回炉登记）。"""
    revisable = bool(query.get("revisable", False))
    if revisable and query.get("vintage") in (None, ""):
        return {"verdict": FIX, "code": "vintage_missing", "blocking": False}
    return {"verdict": PASS, "code": "vintage_ok", "blocking": False}


def pit_check_implicit_latest(query: dict) -> dict:
    """③ 历史序列隐式取最新值 → REJECT(implicit_latest)（阻断）。"""
    if query.get("implicit_latest", False):
        return {"verdict": REJECT, "code": "implicit_latest", "blocking": True}
    return {"verdict": PASS, "code": "no_implicit_latest", "blocking": False}


def pit_check_spot_sample(params: dict, records: list | None = None) -> dict:
    """④ 发布门禁 PIT 无前视抽检：抽检规则参数读 gates.json 的 G1-PIT params。

    B0 = 规则就位、空数据自然通过。有数据时逐条校验 known_at <= as_of。
    """
    sample = (params or {}).get("pit_sample")
    rows = records or []
    if not sample or not rows:
        return {"verdict": PASS, "code": "pit_sample_empty", "blocking": False}
    as_of = sample.get("as_of") if isinstance(sample, dict) else None
    for rec in rows:
        if not check_known_at_before_as_of(rec.get("known_at"), as_of or rec.get("as_of")):
            return {"verdict": REJECT, "code": "pit_sample_lookahead", "blocking": True}
    return {"verdict": PASS, "code": "pit_sample_passed", "blocking": False}


def run_g1_pit_checks(query: dict | None, params: dict | None = None,
                      records: list | None = None) -> list[dict]:
    """对单个查询对象执行 G1-PIT 四检查，返回逐检查判决列表。

    B0 尚无真实查询面：未注入查询（None）时四检查自然通过。
    """
    if query is None:
        return [
            {"check": "as_of", **{"verdict": PASS, "code": "no_query_surface", "blocking": False}},
            {"check": "vintage", "verdict": PASS, "code": "no_query_surface", "blocking": False},
            {"check": "implicit_latest", "verdict": PASS, "code": "no_query_surface", "blocking": False},
            {"check": "pit_sample", **pit_check_spot_sample(params, records)},
        ]
    return [
        {"check": "as_of", **pit_check_as_of(query)},
        {"check": "vintage", **pit_check_vintage(query)},
        {"check": "implicit_latest", **pit_check_implicit_latest(query)},
        {"check": "pit_sample", **pit_check_spot_sample(params, records)},
    ]


# --------------------------------------------------------------- 各门禁执行器
def execute_gate(gate: dict, queries: list | None = None,
                 records: list | None = None) -> dict:
    """按 gate_id 分派执行。G3+ 在 B0 空数据即通过（可运行形态）。"""
    gid = gate["gate_id"]
    params = gate.get("params") or {}

    if gid == "G1-PIT":
        checks = run_g1_pit_checks(queries[0] if queries else None, params, records)
        blocking = [c for c in checks if c["blocking"]]
        fixes = [c for c in checks if c["verdict"] == FIX]
        return {
            "gate_id": gid,
            "passed": not blocking,
            "reading": {"checks": checks, "blocking": len(blocking), "fix": len(fixes)},
            "evidence": {"criterion_ref": gate.get("criterion_ref"),
                         "phase": gate.get("phase")},
        }

    # G0 / G1 / G2 在 B0 = 可运行 + 空数据通过；G3+ 随 B2/B4/B6 启用，B0 同样空数据通过。
    return {
        "gate_id": gid,
        "passed": True,
        "reading": {"status": "empty-data pass", "phase": gate.get("phase")},
        "evidence": {"criterion_ref": gate.get("criterion_ref")},
    }


def run_gates(gate_ids: list[str] | None = None, queries: list | None = None,
              records: list | None = None, gates_path: Path | None = None) -> list[dict]:
    """读 gates.json → 逐门禁执行 → 门禁报告（数组，每条 {gate_id, passed, reading, evidence}）。"""
    doc = load_gates(gates_path)
    gates = doc["gates"]
    if gate_ids:
        wanted = set(gate_ids)
        gates = [g for g in gates if g["gate_id"] in wanted]
    return [execute_gate(g, queries, records) for g in gates]


# ----------------------------------------------------------- verify-manifest
def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def verify_manifest(release_dir: str | Path,
                    gates_path: Path | None = None) -> list[dict]:
    """对 release 目录逐件复算 SHA-256 与 manifest.json contents 一致。

    内嵌 G1-PIT 检查④（发布门禁 PIT 无前视抽检位）：抽检规则参数读 gates.json 的
    G1-PIT params——B0 规则就位、空数据自然通过。
    """
    rdir = Path(release_dir)
    results: list[dict] = []
    mpath = rdir / "manifest.json"
    if not mpath.is_file():
        results.append({"gate_id": "verify-manifest", "passed": False,
                        "reading": {"error": f"manifest.json not found: {mpath}"},
                        "evidence": {"release_dir": str(rdir)}})
        return results

    manifest = json.loads(mpath.read_text(encoding="utf-8"))
    contents = manifest.get("contents", [])
    mismatches = []
    for item in contents:
        fpath = rdir / item["path"]
        if not fpath.is_file():
            mismatches.append({"path": item["path"], "issue": "missing file"})
            continue
        actual = sha256_file(fpath)
        if actual != item.get("sha256"):
            mismatches.append({"path": item["path"], "issue": "checksum mismatch",
                               "expected": item.get("sha256"), "actual": actual})
    results.append({
        "gate_id": "verify-manifest",
        "passed": not mismatches,
        "reading": {"checked": len(contents), "mismatch": len(mismatches),
                    "release_version": manifest.get("release_version")},
        "evidence": {"mismatches": mismatches, "release_dir": str(rdir)},
    })

    pit_params = {}
    try:
        for g in load_gates(gates_path)["gates"]:
            if g["gate_id"] == "G1-PIT":
                pit_params = g.get("params") or {}
    except (OSError, ValueError):
        pit_params = {}
    spot = pit_check_spot_sample(pit_params, manifest.get("records"))
    results.append({
        "gate_id": "G1-PIT",
        "passed": not spot["blocking"],
        "reading": {"pit_sample_check": spot},
        "evidence": {"criterion_ref": "DESIGN §8.7 G1-PIT 行", "release_dir": str(rdir)},
    })
    return results


# ------------------------------------------------------------------ CLI
def _emit(report) -> None:
    print(json.dumps(report, ensure_ascii=False, indent=2))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="gatekeeper.py", description="finance2kg 门禁执行入口")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_run = sub.add_parser("run", help="逐门禁执行并输出门禁报告 JSON")
    p_run.add_argument("--gates", help="逗号分隔门禁 id，例如 G1-PIT")
    p_run.add_argument("--query-file", help="可选：查询对象 JSON（dict 或 list），注入 G1-PIT 检查面")
    p_run.add_argument("--report-out", default=str(REPORT_PATH),
                       help="门禁报告持久化路径（report 子命令的读取面）")

    p_vm = sub.add_parser("verify-manifest", help="release 目录 manifest checksum 复算")
    p_vm.add_argument("release_dir")

    p_rep = sub.add_parser("report", help="输出最近一次 run 的门禁报告")
    p_rep.add_argument("--report-out", default=str(REPORT_PATH),
                       help="读取门禁报告的路径")

    args = parser.parse_args(argv)

    if args.cmd == "run":
        gate_ids = args.gates.split(",") if args.gates else None
        queries = None
        if args.query_file:
            payload = json.loads(Path(args.query_file).read_text(encoding="utf-8"))
            queries = payload if isinstance(payload, list) else [payload]
        report = run_gates(gate_ids, queries)
        out = Path(args.report_out)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
        _emit(report)
        return 0 if all(r["passed"] for r in report) else 1

    if args.cmd == "verify-manifest":
        report = verify_manifest(args.release_dir)
        _emit(report)
        return 0 if all(r["passed"] for r in report) else 1

    if args.cmd == "report":
        path = Path(args.report_out)
        _emit(json.loads(path.read_text(encoding="utf-8")) if path.is_file() else [])
        return 0

    return 2


if __name__ == "__main__":
    sys.exit(main())
