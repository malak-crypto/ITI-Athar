import csv
from decimal import Decimal


def main():
    daily_sales = {}

    with open("orders.csv", encoding="utf-8", newline="") as orders_file:
        orders = csv.DictReader(orders_file)

        for order in orders:
            order_date = order["date"]
            if order_date not in daily_sales:
                daily_sales[order_date] = {
                    "paid_orders": 0,
                    "revenue": Decimal("0.00"),
                    "products": {},
                }

            if order["status"] == "paid":
                quantity = int(order["qty"])
                unit_price = Decimal(order["unit_price"])
                day = daily_sales[order_date]
                day["paid_orders"] += 1
                day["revenue"] += quantity * unit_price
                product = order["product"]
                day["products"][product] = (
                    day["products"].get(product, 0) + quantity
                )

    for order_date, day in daily_sales.items():
        if day["products"]:
            best_seller = max(day["products"], key=day["products"].get)
        else:
            best_seller = "N/A"

        print(
            f"{order_date} | {day['paid_orders']} | "
            f"{day['revenue']:.2f} EGP | {best_seller}"
        )


if __name__ == "__main__":
    main()
