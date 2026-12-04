import csv
import random
from pathlib import Path


FIELDS = ["order_id", "date", "customer", "product", "qty", "unit_price", "status"]
OUTPUT = Path(__file__).with_name("orders.csv")


def main():
    randomizer = random.Random(42)
    rows = [
        ["O001", "2026-11-30", "أحمد", "Lamp", "2", "100.00", "paid"],
        ["O002", "2026-11-30", "Maya", "Candle", "3", "100.00", "paid"],
        ["O003", "2026-11-27", "Omar", "Lamp", "2", "15.00", "refunded"],
        ["O004", "2026-11-27", "ليلى", "Candle", "1", "8.00", "refunded"],
        ["O005", "2026-11-29", "Nour", "Candle", "2", "4.00", "paid"],
        ["O006", "2026-11-29", "Sam", "Candle", "3", "4.00", "paid"],
        ["O007", "2026-11-29", "هند", "Lamp", "5", "6.00", "paid"],
        ["O008", "2026-11-28", "Rami", "Book", "1", "abc", "paid"],
        ["O009", "30/11/2026", "Mona", "Book", "1", "12.00", "paid"],
        ["O010", "2026-11-28", "Yara", "Mug", "3", "0.10", "paid"],
    ]

    customers = ["Ali", "Sara", "يوسف", "Emma", "كريم", "Lina"]
    products = ["Lamp", "Candle", "Book", "Mug"]
    dates = ["2026-11-28", "2026-11-30", "2026-12-01", "2026-12-02"]
    prices = ["5.00", "8.50", "12.00", "20.00"]

    for number in range(11, 31):
        rows.append([
            "O" + str(number).zfill(3),
            randomizer.choice(dates),
            randomizer.choice(customers),
            randomizer.choice(products),
            str(randomizer.randint(1, 5)),
            randomizer.choice(prices),
            randomizer.choice(["paid", "refunded"]),
        ])

    randomizer.shuffle(rows)
    with OUTPUT.open("w", encoding="utf-8", newline="") as orders_file:
        writer = csv.writer(orders_file)
        writer.writerow(FIELDS)
        writer.writerows(rows)


if __name__ == "__main__":
    main()
