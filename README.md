# Personal Budget Manager (Practice 2 – pandas)

Extends the Practice 1 Budget Manager with pandas-based analysis of income and expenses.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt

## Interpretation

**Two numerical findings**
1. Rent is the dominant expense: it accounts for 79.22 % of all spending in the sample.
2. The balance is positive in both months (1 606.05 EUR in September and 1 624.35 EUR in October).

**One limitation**
The dataset contains only one currency (EUR) and a small number of categories. Results cannot be generalised to multi-currency budgets or to categories that were rejected during validation (e.g. “health”).

## Commit

Commit used for assessment: `b6db2f7350c8912af28cbff758d653c54d7b8be9`