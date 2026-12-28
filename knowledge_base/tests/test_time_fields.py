"""三时间字段两不变式测试（B0-T03，DESIGN §9.5 注记项 / B0_DETAIL_DESIGN §7）。

不变式：known_at <= as_of（先知后查）、valid_from <= valid_to（区间自洽，
valid_to 为 null = 现行有效）。

Run: python -m unittest discover knowledge_base/tests -v
"""
import sys
import unittest
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "knowledge_base" / "quality"))

import gatekeeper as gk  # noqa: E402


class TestKnownAtBeforeAsOf(unittest.TestCase):
    def test_violation_rejected(self):
        self.assertFalse(gk.check_known_at_before_as_of(
            "2026-03-01T00:00:00", "2026-01-31T00:00:00"))
        self.assertFalse(gk.check_known_at_before_as_of(
            datetime(2026, 3, 1), datetime(2026, 1, 31)))

    def test_legal_passes(self):
        self.assertTrue(gk.check_known_at_before_as_of(
            "2026-01-15T00:00:00", "2026-01-31T00:00:00"))

    def test_equal_boundary_passes(self):
        self.assertTrue(gk.check_known_at_before_as_of(
            "2026-01-31", "2026-01-31"))

    def test_missing_side_rejected(self):
        self.assertFalse(gk.check_known_at_before_as_of(None, "2026-01-31"))
        self.assertFalse(gk.check_known_at_before_as_of("2026-01-15", None))


class TestValidInterval(unittest.TestCase):
    def test_violation_rejected(self):
        self.assertFalse(gk.check_valid_interval(
            "2026-06-30T00:00:00", "2026-01-01T00:00:00"))

    def test_legal_passes(self):
        self.assertTrue(gk.check_valid_interval(
            "2026-01-01T00:00:00", "2026-06-30T00:00:00"))

    def test_null_valid_to_is_current(self):
        self.assertTrue(gk.check_valid_interval("2026-01-01T00:00:00", None))

    def test_missing_valid_from_rejected(self):
        self.assertFalse(gk.check_valid_interval(None, "2026-06-30"))


if __name__ == "__main__":
    unittest.main()
