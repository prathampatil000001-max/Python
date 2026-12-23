# Dictionary Methods: keys(), values(), items(), get() and clear()
# Q1. Student Details
# Create a dictionary with a student's name, roll_no, course and city. Print all keys using keys() and all values using values().

student = {
    "name": "Aarav Patel",
    "roll_no": 101,
    "course": "Computer Science",
    "city": "Ahmedabad",
}

print("Keys:", list(student.keys()))
print("Values:", list(student.values()))


# Q2. Key-Value Pairs
# Create a dictionary of five countries and their capitals. Use items() and a loop to print each pair as The capital of India is New Delhi.

capitals = {
    "India": "New Delhi",
    "Japan": "Tokyo",
    "France": "Paris",
    "Canada": "Ottawa",
    "Brazil": "Brasília",
}

for country_name, capital_name in capitals.items():
    print(f"The capital of {country_name} is {capital_name}.")

# Q3. Safe Access
# Given book = {"title": "Python Basics", "author": "R. Sharma", "price": 450}, use get() to print the title, the price and the publisher. If the publisher is missing, print Not Available.

book = {"title": "Python Basics", "author": "R. Sharma", "price": 450}
print("Title:", book.get("title", "Not Available"))
print("Price:", book.get("price", "Not Available"))
print("Publisher:", book.get("publisher", "Not Available"))

# Q4. Clearing a Cart
# Create a shopping cart dictionary with four items and their quantities. Print it, empty it using clear(), and print it again.

cart = {
    "apples": 4,
    "milk": 2,
    "bread": 1,
    "eggs": 12,
}

print( "cart clear hone se pehle ",cart)
cart.clear()
print("cart clear hone ke baad ",cart)

# Q5. Total Marks
# Store the marks of five subjects in a dictionary. Using values(), find the total, average, highest and lowest marks.

subjects={
    "hindi":20,
    "English":80,
    "geo":66,
    "history":50,
    "Grammer":77
}
score=list(subjects.values())

total=sum(score)
average=total/len(score)
highest=max(score)
lowest=min(score)
print(f"the total marks is {total}")
print(f"the Average marks is:-{average}")
print(f"the highest marks:-{highest}")
print(f"The lowest marks is :-{lowest}")

# Q6. Search a Product
# Create a dictionary of products and prices. Accept a product name from the user and print its price using get(). Show Product not found if it is not available.

products = {"pen": 10, "book": 50, "bag": 500}

name = input("Enter product: ")
print(products.get(name, "Product not found"))


# Q7. Check Key and Value
# Given fruits = {"Apple": 120, "Banana": 50, "Mango": 90}, accept a fruit name and check it using keys(). Then accept a price and check it using values().
fruits = {"Apple": 120, "Banana": 50, "Mango": 90}

fruit = input("Enter fruit name: ")
if fruit in fruits.keys():
    print("Fruit exists")
else:
    print("Fruit not found")

price = int(input("Enter price: "))
if price in fruits.values():
    print("Price exists")
else:
    print("Price not found")

# Q8. Employee Salaries
# Create a dictionary of five employees and their salaries. Use items() to print employees earning more than ₹40,000, and count them.
employees = {
    "Rahul": 35000,
    "Amit": 45000,
    "Priya": 55000,
    "Neha": 30000,
    "Rohan": 60000
}
count = 0
for name, salary in employees.items():
    if salary > 40000:
        print(name, salary)
        count += 1

print("Total employees earning more than 40000:", count)

# Q9. Even and Odd Values
# Given numbers = {"a": 11, "b": 24, "c": 37, "d": 48, "e": 50}, use items() to print the keys with even values and the keys with odd values separately.
numbers = {
    "a": 11,
    "b": 24,
    "c": 37,
    "d": 48,
    "e": 50
}
print("Even values:")
for key, value in numbers.items():
    if value % 2 == 0:
        print(key)

print("Odd values:")
for key, value in numbers.items():
    if value % 2 != 0:
        print(key)

# Q10. Total Revenue Using Two Dictionaries
# Given:

# price = {"Pen": 10, "Notebook": 50, "Bag": 700, "Bottle": 250}
# quantity_sold = {"Pen": 120, "Notebook": 45, "Bag": 8, "Bottle": 20}
# Calculate the revenue of each product and the total revenue of all products.
price = {
    "Pen": 10,
    "Notebook": 50,
    "Bag": 700,
    "Bottle": 250
}
quantity_sold = {
    "Pen": 120,
    "Notebook": 45,
    "Bag": 8,
    "Bottle": 20
}
total_revenue = 0
for product, cost in price.items():
    revenue = cost * quantity_sold[product]
    print(product, "Revenue:", revenue)
    total_revenue += revenue
print("Total Revenue:", total_revenue)

# Q11. Student Report
# Given:
# students = {
    # "Aisha": {"Maths": 85, "Science": 96, "English": 78},
    # "Rahul": {"Maths": 62, "Science": 58, "English": 70},
    # "Meena": {"Maths": 95, "Science": 92, "English": 98}
# }
# Use items() and values() to print each student's subject marks, total and percentage (each subject is out of 100).





















# Q13. Low Stock Alert
# Create a dictionary of products and their stock quantities. Use items() to print the products with stock below 10. Then find the total stock using values().
products = {
    "Pen": 5,
    "Notebook": 15,
    "Bag": 8,
    "Bottle": 20,
    "Pencil": 3
}
print("Low Stock Products:")
for name, stock in products.items():
    if stock < 10:
        print(name, ":", stock)

total_stock = sum(products.values())

print("Total Stock:", total_stock)

# Q14. Phone Book
# Write a menu-driven program with these options: search a contact using get(), show all names using keys(), show all contacts using items(), delete all contacts using clear() and exit.

# Q15. Restaurant Bill
# Create a menu dictionary of dishes and prices, and an empty order dictionary. Display the menu using items(). Accept dishes and quantities from the user, check each price with get(), print the bill with the grand total and then empty the order using clear()