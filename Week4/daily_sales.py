import csv
import sys
from datetime import date
from decimal import Decimal, InvalidOperation


def main():
    daily_sales = {}
    invalid_rows_found = False

    with open("orders.csv", encoding="utf-8", newline="") as orders_file:
        orders = csv.DictReader(orders_file)

        for order in orders:
            order_id = order["order_id"]
            try:
                parsed_date = date.fromisoformat(order["date"])
                if parsed_date.isoformat() != order["date"]:
                    raise ValueError("date must use YYYY-MM-DD")
                quantity = int(order["qty"])
                unit_price = Decimal(order["unit_price"])
                if not unit_price.is_finite():
                    raise ValueError("unit price must be finite")
            except (ValueError, InvalidOperation):
                print(
                    f"Warning: invalid date or number in order {order_id}; "
                    "skipping row.",
                    file=sys.stderr,
                )
                invalid_rows_found = True
                continue

            order_date = parsed_date.isoformat()
            if order_date not in daily_sales:
                daily_sales[order_date] = {
                    "paid_orders": 0,
                    "revenue": Decimal("0.00"),
                    "products": {},
                }

            if order["status"] == "paid":
                day = daily_sales[order_date]
                day["paid_orders"] += 1
                day["revenue"] += quantity * unit_price
                product = order["product"]
                day["products"][product] = (
                    day["products"].get(product, 0) + quantity
                )

    for order_date in sorted(daily_sales):
        day = daily_sales[order_date]
        best_seller = None
        highest_quantity = -1
        for product, quantity_sold in day["products"].items():
            if quantity_sold > highest_quantity or (
                quantity_sold == highest_quantity
                and (best_seller is None or product < best_seller)
            ):
                best_seller = product
                highest_quantity = quantity_sold

        print(
            f"{order_date} | {day['paid_orders']} | "
            f"{day['revenue']:.2f} EGP | {best_seller or 'N/A'}"
        )

    return 1 if invalid_rows_found else 0


if __name__ == "__main__":
    raise SystemExit(main())
