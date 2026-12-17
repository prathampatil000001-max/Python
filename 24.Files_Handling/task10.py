import json

with open("inventory01.json", "r") as file:
    products = json.load(file)

pid = int(input())
new_quantity = int(input())

found = False

for product in products:
    if product["id"] == pid:
        product["quantity"] = new_quantity
        found = True
        break

if found:
    with open("inventory.json", "w") as file:
        json.dump(products, file, indent=4)
else:
    print("Product not found")