# Daily Sales Summary

## Objective

The module reads a CSV file containing customer orders and produces a daily summary of paid orders, total revenue and the best-selling product.

## Input and output

Input: orders.csv containing order_id, date, customer, product, qty, unit_price and status.

Output: one summary per day showing the date, paid-order count, revenue in EGP and best-selling product.

## Rules

- Only paid orders contribute to revenue and product sales.
- Revenue is calculated using quantity × unit price and displayed with two decimal places.
- Money is handled using Decimal.
- Dates must follow YYYY-MM-DD and be displayed oldest first.
- Days without paid orders appear with zero orders, 0.00 EGP and N/A as the best-selling product.
- Product ties are resolved alphabetically.
- Invalid numbers or dates produce warnings containing the order ID. Processing continues, but the program exits with code 1.
- An empty file produces no summaries and exits with code 0.
- Files are read using UTF-8-compatible encoding.

## Expected checks

1. Two paid orders with quantities 2 and 3 at 100.00 EGP each → 2 paid orders, 500.00 EGP revenue.
2. A day containing only refunded orders → 0 paid orders, 0.00 EGP, N/A.
3. Lamp and Candle each sell 5 units → Candle is the best-selling product.
4. An order with unit_price abc → warning containing its order ID, skip the row, exit code 1.
5. An order dated 30/11/2026 → warning containing its order ID, skip the row, exit code 1.
6. An empty CSV file → no summaries, exit code 0.
7. Orders dated 2026-11-30 and 2026-11-28 → November 28 appears first.
8. A valid paid order with an Arabic customer name → processed normally.
9. Three units at 0.10 EGP → 0.30 EGP revenue.