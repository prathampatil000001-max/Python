
import csv

employee = [103, "Amit"]

with open("employees.csv", "a", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(employee)

print("Employee added successfully!")
