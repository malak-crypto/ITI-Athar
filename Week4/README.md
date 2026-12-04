# Daily Sales Summary

Reads `orders.csv` and prints each day's paid-order count, revenue in EGP, and best-selling product.

Run these commands from this directory with Python 3.11 or newer:

```text
python make_data.py
python daily_sales.py
python check.py
```

Revenue uses `Decimal`. Invalid rows produce warnings and make `daily_sales.py` exit with code 1; valid rows are still summarized.
