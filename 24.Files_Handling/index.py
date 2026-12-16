import json

with open('Python/24.Files_Handling/student.json', 'r', encoding='utf-8') as file:
    student = json.load(file)
print(student["company"])    
print(student["location"])
for user in student["users"]:
    print(user["name"])

for user in student["users"]:
    if user["name"] == "Darsh":
        print(user["age"])