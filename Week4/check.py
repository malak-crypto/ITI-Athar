import csv
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parent
PROGRAM = ROOT / "daily_sales.py"
FIELDS = ["order_id", "date", "customer", "product", "qty", "unit_price", "status"]


class DailySalesChecks(unittest.TestCase):
    def run_orders(self, rows=None, empty=False):
        with tempfile.TemporaryDirectory() as temp_dir:
            orders_path = Path(temp_dir) / "orders.csv"
            if empty:
                orders_path.write_bytes(b"")
            else:
                with orders_path.open("w", encoding="utf-8", newline="") as orders_file:
                    writer = csv.writer(orders_file)
                    writer.writerow(FIELDS)
                    writer.writerows(rows)
            return subprocess.run(
                [sys.executable, str(PROGRAM)],
                cwd=temp_dir,
                capture_output=True,
                text=True,
                encoding="utf-8",
                check=False,
            )

    def test_paid_order_count_and_revenue(self):
        result = self.run_orders([
            ["A1", "2026-11-30", "Ali", "Candle", "2", "100.00", "paid"],
            ["A2", "2026-11-30", "Maya", "Candle", "3", "100.00", "paid"],
        ])
        self.assertEqual(result.returncode, 0)
        self.assertIn("2026-11-30 | 2 | 500.00 EGP | Candle", result.stdout)

    def test_refunded_only_day(self):
        result = self.run_orders([
            ["R1", "2026-11-27", "Ali", "Lamp", "2", "15.00", "refunded"],
        ])
        self.assertEqual(result.returncode, 0)
        self.assertIn("2026-11-27 | 0 | 0.00 EGP | N/A", result.stdout)

    def test_product_tie_uses_alphabetical_order(self):
        result = self.run_orders([
            ["T1", "2026-11-29", "Ali", "Lamp", "5", "1.00", "paid"],
            ["T2", "2026-11-29", "Maya", "Candle", "2", "1.00", "paid"],
            ["T3", "2026-11-29", "Sam", "Candle", "3", "1.00", "paid"],
        ])
        self.assertEqual(result.returncode, 0)
        self.assertIn("2026-11-29 | 3 | 10.00 EGP | Candle", result.stdout)

    def test_invalid_price_warns_skips_row_and_returns_one(self):
        result = self.run_orders([
            ["BADPRICE", "2026-11-28", "Ali", "Lamp", "1", "abc", "paid"],
        ])
        self.assertEqual(result.returncode, 1)
        self.assertIn("BADPRICE", result.stderr)
        self.assertEqual(result.stdout.strip(), "")

    def test_invalid_date_warns_skips_row_and_returns_one(self):
        result = self.run_orders([
            ["BADDATE", "30/11/2026", "Ali", "Lamp", "1", "2.00", "paid"],
        ])
        self.assertEqual(result.returncode, 1)
        self.assertIn("BADDATE", result.stderr)
        self.assertEqual(result.stdout.strip(), "")

    def test_empty_file_has_no_summaries_and_returns_zero(self):
        result = self.run_orders(empty=True)
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout.strip(), "")

    def test_summaries_are_oldest_first(self):
        result = self.run_orders([
            ["LATE", "2026-11-30", "Ali", "Lamp", "1", "1.00", "paid"],
            ["EARLY", "2026-11-28", "Maya", "Mug", "1", "1.00", "paid"],
        ])
        self.assertEqual(result.returncode, 0)
        dates = [line[:10] for line in result.stdout.splitlines() if line[:10].startswith("2026-")]
        self.assertEqual(dates, ["2026-11-28", "2026-11-30"])

    def test_arabic_customer_is_processed(self):
        result = self.run_orders([
            ["ARABIC", "2026-11-30", "أحمد", "Lamp", "1", "2.00", "paid"],
        ])
        self.assertEqual(result.returncode, 0)
        self.assertIn("2026-11-30 | 1 | 2.00 EGP | Lamp", result.stdout)

    def test_decimal_revenue_is_exact(self):
        result = self.run_orders([
            ["DECIMAL", "2026-11-28", "Ali", "Mug", "3", "0.10", "paid"],
        ])
        self.assertEqual(result.returncode, 0)
        self.assertIn("2026-11-28 | 1 | 0.30 EGP | Mug", result.stdout)


if __name__ == "__main__":
    unittest.main()
