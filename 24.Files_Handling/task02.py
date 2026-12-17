import csv

products = [["Pen", 10], ["Notebook", 50], ["Pencil", 5]]

with open("products.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["name", "price"])
    writer.writerows(products)

print("CSV file created successfully!")
