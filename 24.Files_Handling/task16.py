import json
import csv

with open("products.json", "r") as file:
    products = json.load(file)

report = {}
total_revenue = 0

for pid in products:
    report[pid] = {
        "name": products[pid]["name"],
        "quantity_sold": 0,
        "revenue": 0
    }

with open("sales.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        pid = row["product_id"]
        quantity = int(row["quantity"])

        price = products[pid]["price"]

        report[pid]["quantity_sold"] += quantity
        report[pid]["revenue"] += price * quantity

        total_revenue += price * quantity

result = {
    "products": report,
    "total_revenue": total_revenue
}

with open("sales_report.json", "w") as file:
    json.dump(result, file, indent=4)