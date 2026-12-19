import json 

with open("student01.json","r",encoding="utf-8")as file:
    students=json.load(file)

print(students[0]["name"])
for student in students:
    if student["marks"]>=80:
        print(student["name"],student["marks"])