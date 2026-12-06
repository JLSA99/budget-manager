# Personal Budget Manager (Practice 2 – pandas)

Extends the Practice 1 Budget Manager with pandas-based analysis of income and expenses.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Commands

All commands are run from the project root with `PYTHONPATH=src`.

```bash
# Full analysis
PYTHONPATH=src python -m budget_manager.cli data/sample_transactions.csv analyse

# Filter by year-month and/or category
PYTHONPATH=src python -m budget_manager.cli data/sample_transactions.csv filter --year-month 2026-09
PYTHONPATH=src python -m budget_manager.cli data/sample_transactions.csv filter --category food

# Export monthly summary and expense ranking as CSV
PYTHONPATH=src python -m budget_manager.cli data/sample_transactions.csv export
```

Exported files go into a `reports/` folder (`reports/monthly_summary.csv` and `reports/category_ranking.csv`) and never overwrite the original CSV.

If the same id appears more than once, the first valid row is kept and later rows with that id are reported as invalid.

## Tests

```bash
PYTHONPATH=src python -m unittest tests/test_budget.py -v
```

## Sample data

- `data/sample_transactions.csv` – 22 rows (20 valid after validation)
- `data/sample_invalid.csv` – contains duplicate ID, invalid date and invalid amount

## Known limitations

- Only EUR is supported.
- Categories are limited to the list defined in `models.py`.
- Tiny positive amounts that round to zero are rejected.

## Interpretation

### Two numerical findings

1. Rent is the dominant expense: it accounts for 79.22 % of all spending in the sample.
2. The balance is positive in both months (1 606.05 EUR in September and 1 624.35 EUR in October).

### One limitation

The dataset contains only one currency (EUR) and a small number of categories. Results cannot be generalised to multi-currency budgets or to categories that were rejected during validation (e.g. "health").

## Commit

Commit used for assessment: `1c4258f297a51f19a1f90238531ece449b8ca6c5`