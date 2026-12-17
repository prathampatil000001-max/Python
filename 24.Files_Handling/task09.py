import json

with open("school.json", "r") as file:
    students = json.load(file)

if len(students) == 0:
    print("No students found")
else:
    highest = max(student["marks"] for student in students)

    for student in students:
        if student["marks"] == highest:
            print(student["name"], ":", student["marks"])