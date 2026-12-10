"""Regression coverage for the daily budget reset behavior."""
from datetime import datetime as RealDateTime, timedelta, timezone
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "api-gateway" / "production"))
import cost_guard as cost_guard_module  # noqa: E402


class FakeDateTime:
    current = RealDateTime(2026, 12, 10, 23, 59, tzinfo=timezone.utc)

    @classmethod
    def now(cls, tz=None):
        if tz is None:
            return cls.current.replace(tzinfo=None)
        return cls.current.astimezone(tz)


class CostGuardDailyResetTests(unittest.TestCase):
    def test_global_and_user_budgets_reset_at_utc_midnight(self):
        with patch.object(cost_guard_module, "datetime", FakeDateTime):
            guard = cost_guard_module.CostGuard(
                daily_budget_usd=1.0,
                global_daily_budget_usd=0.0001,
            )
            guard.record_usage("student", input_tokens=1000, output_tokens=0)
            with self.assertRaises(cost_guard_module.HTTPException) as caught:
                guard.check_budget("student")
            self.assertEqual(caught.exception.status_code, 402)

            FakeDateTime.current += timedelta(minutes=2)
            guard.check_budget("student")
            usage = guard.get_usage("student")
            self.assertEqual(usage["requests"], 0)
            self.assertEqual(usage["cost_usd"], 0)
            self.assertEqual(guard._global_cost, 0)
            self.assertEqual(guard._global_today, "2026-12-11")


if __name__ == "__main__":
    unittest.main()