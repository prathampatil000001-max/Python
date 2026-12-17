import csv
import json

students = []

with open("students01.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        student = {
            "name": row["name"],
            "marks": int(row["marks"])
        }
        students.append(student)

with open("students02.json", "w") as file:
    json.dump(students, file, indent=4)