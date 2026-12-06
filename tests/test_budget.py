# test_budget.py
import sys
import unittest
from pathlib import Path

# Make "src" importable.
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from budget_manager.analysis import (
    load_and_validate_csv,
    overview,
    filter_transactions,
    monthly_summary,
    expense_ranking,
)
from budget_manager.validation import validate_transaction


class BudgetTests(unittest.TestCase):

    def setUp(self):
        # Load the valid sample once for the tests that need it.
        self.valid, self.invalid, self.dups = load_and_validate_csv(
            ROOT / "data" / "sample_transactions.csv"
        )

    # 1. Normal summary
    def test_overview_normal(self):
        result = overview(self.valid)
        self.assertEqual(result["transactions"], 20)
        eur = result["by_currency"]["EUR"]
        self.assertAlmostEqual(eur["income"], 5250.0)
        self.assertAlmostEqual(eur["expenses"], 2019.6)
        self.assertAlmostEqual(eur["balance"], 3230.4)

    # 2. Filter
    def test_filter_by_year_month(self):
        filtered = filter_transactions(self.valid, year_month="2026-09")
        self.assertEqual(len(filtered), 11)
        self.assertTrue(all(filtered["date"].str.startswith("2026-09")))

    # 3. Boundary case (empty after filter)
    def test_filter_no_matches(self):
        filtered = filter_transactions(self.valid, year_month="2025-01")
        self.assertEqual(len(filtered), 0)

    # 4. Invalid data
    def test_invalid_sample_is_detected(self):
        valid, invalid, dups = load_and_validate_csv(
            ROOT / "data" / "sample_invalid.csv"
        )
        self.assertGreater(len(invalid), 0)
        self.assertTrue(any("Duplicate ID" in msg for msg in dups))

    # 5. Export / read-back
    def test_export_read_back(self):
        import tempfile
        import pandas as pd

        monthly = monthly_summary(self.valid)
        ranking = expense_ranking(self.valid)

        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            monthly.to_csv(tmp_path / "monthly_summary.csv", index=False)
            ranking.to_csv(tmp_path / "expense_ranking.csv", index=False)

            # Read them back and check they match.
            monthly_back = pd.read_csv(tmp_path / "monthly_summary.csv")
            ranking_back = pd.read_csv(tmp_path / "expense_ranking.csv")
            self.assertEqual(len(monthly_back), len(monthly))
            self.assertEqual(len(ranking_back), len(ranking))

    # Keep the original boundary test for amounts
    def test_negative_and_zero_amount_rejected(self):
        for bad_amount in ["-5", "0"]:
            raw = {"id": "T001", "date": "2026-09-04", "kind": "expense",
                   "category": "food", "amount": bad_amount, "currency": "EUR"}
            with self.assertRaises(ValueError) as problem:
                validate_transaction(raw)
            self.assertIn("amount must be > 0", str(problem.exception))


if __name__ == "__main__":
    unittest.main()