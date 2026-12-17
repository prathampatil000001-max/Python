
import csv

search = input("Enter product name: ")

found = False

with open("products.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        if row["name"].lower() == search.lower():
            print(row["name"] + ": " + row["price"])
            found = True
            break

if found == False:
    print("Product not found")
