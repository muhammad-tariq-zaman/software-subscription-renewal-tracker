import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import unittest
from datetime import date
from main import days_until, load_subscriptions, verdict


class TestSoftwareSubscriptionRenewalTracker(unittest.TestCase):
    AS_OF = date(2026, 11, 19)

    def test_overdue_is_renew_now(self):
        label, detail = verdict(days_until(date(2026, 10, 30), self.AS_OF))
        self.assertEqual(label, "RENEW NOW")
        self.assertIn("overdue by 20 days", detail)

    def test_today_is_renew_now(self):
        label, detail = verdict(days_until(date(2026, 11, 19), self.AS_OF))
        self.assertEqual(label, "RENEW NOW")
        self.assertEqual(detail, "renews today")

    def test_30_days_is_renew_now(self):
        label, _ = verdict(days_until(date(2026, 12, 19), self.AS_OF))
        self.assertEqual(label, "RENEW NOW")

    def test_31_days_is_upcoming(self):
        label, _ = verdict(days_until(date(2026, 12, 20), self.AS_OF))
        self.assertEqual(label, "UPCOMING")

    def test_90_days_is_upcoming(self):
        label, _ = verdict(days_until(date(2027, 2, 17), self.AS_OF))
        self.assertEqual(label, "UPCOMING")

    def test_91_days_is_later(self):
        label, _ = verdict(days_until(date(2027, 2, 18), self.AS_OF))
        self.assertEqual(label, "LATER")

    def test_invalid_date_row_skipped(self):
        import tempfile
        with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False) as f:
            f.write("subscription,vendor,renewal_date,annual_cost_usd\n"
                    "Bad,Vendor,soon,100\nGood,Vendor,2026-12-01,50\n")
            path = f.name
        subs, skipped = load_subscriptions(path)
        self.assertEqual(len(subs), 1)
        self.assertEqual(skipped, 1)
        os.unlink(path)


if __name__ == "__main__":
    unittest.main()
