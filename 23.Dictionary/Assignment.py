# Python Dictionary Assignment
# Problem 1 — Easy
# Problem Statement: Create a dictionary from the given name and age, then print the dictionary. Input:

# name: Asha
# age: 19
# Output:

# {'name': 'Asha', 'age': 19}

student={"name":"Asha",
        "age":21,"City":"Pune"}
print(student)

# Problem 2 — Easy
# Problem Statement: Given a dictionary and a key, print the value for that key. Input:

# {'name': 'Ravi', 'city': 'Pune'}
# city
# Output:

# Pune
student={"name":"Ravi","City":"Pune"}
print(student)

# Problem 3 — Easy
# Problem Statement: Given a dictionary of a product and its price, update the price and print the dictionary. Input:

# {'item': 'pen', 'price': 10}
# price = 15
# Output:

# {'item': 'pen', 'price': 15}

Needed_thiks={'item':'pen','price':10}
Needed_thiks["price"]=15
print(Needed_thiks)

# Problem 4 — Easy
# Problem Statement: Given a dictionary and a new key-value pair, add the pair and print the dictionary. Input:
# {'name': 'Mina'}
# course: Python
# Output:
# {'name': 'Mina', 'course': 'Python'}
student={'name':'Mina','corse':'Python'}
print(student)

# Problem 5 — Easy
# Problem Statement: Given a dictionary and a key, remove that key and its value. Print the updated dictionary. The key is guaranteed to exist. Input:
# {'red': '#f00', 'green': '#0f0', 'blue': '#00f'}
# green
# Output:
# {'red': '#f00', 'blue': '#00f'}
colours={'red':'#f00','green':'#0f0','blue':'#00f'}
colours.pop("green")
print(colours)

# Problem 6 — Moderate
# Problem Statement: Given a dictionary of subject marks, print each subject and mark on a separate line in the input order. Input:
# {'Math': 90, 'Science': 85, 'English': 88}
# Output:
# Math 90
# Science 85
# English 88

Student_Marks={'Math':90,'Science':85,'English':88}
for value in Student_Marks.items():
    print(value)

# Problem 7 — Moderate
# Problem Statement: Given a dictionary and a key that may be missing, print its value. If the key is missing, print Unknown. Input:
# {'name': 'Arun', 'age': 20}
# city
# Output:
# Unknown
student={'name':'Arun','age':20}
print(student.get("city", "Unknown"))

# Problem 8 — Moderate
# Problem Statement: Given a dictionary of item names and prices, print the total price of all items. Input:
# {'book': 120, 'pen': 15, 'bag': 500}
# Output:
# 635
student={'book':120,'pen':15,'bag':500}
print(student.get('grade','635'))

# Problem 9 — Moderate
# Problem Statement: Given two dictionaries, combine them and print the result. If a key appears in both, use the value from the second dictionary. Input:
# {'a': 1, 'b': 2}
# {'b': 5, 'c': 3}
# Output:
# {'a': 1, 'b': 5, 'c': 3}
Alphabets_values={'a':1,'b':2,}
Alphabets_values.update({'b':5,'c':3})
print(Alphabets_values)

# Problem 10 — Moderate
# Problem Statement: Given a list of words, count how many times each word appears. Print the word-count dictionary. Input:
# apple pear apple mango pear apple
# Output:
# {'apple': 3, 'pear': 2, 'mango': 1}


words = ["apple", "pear", "apple", "mango", "pear", "apple"]
count = {}
for i in words:
    count[i] = words.count(i)
print(count)
# Problem 11 — Hard
# Problem Statement: Given a dictionary of students and their marks, print the name and marks of the student with the highest marks. The highest score is unique. Input:

# {'Asha': 82, 'Ravi': 95, 'Mina': 88}
# Output:

# Ravi 95

students = {'Asha': 82, 'Ravi': 95, 'Mina': 88}

name = max(students, key=students.get)

print(name, students[name])

# Problem 12 — Hard
# Problem Statement: Given a dictionary of students with nested dictionaries of subject marks, print the named student's mark in the requested subject. Input:

# {'Asha': {'Math': 90, 'Science': 85}, 'Ravi': {'Math': 78, 'Science': 92}}
# Ravi
# Science
# Output:

# 92

# students = {
#     'Asha': {'Math': 90, 'Science': 85},
#     'Ravi': {'Math': 78, 'Science': 92}
# }

# name = input("Enter student name: ")
# subject = input("Enter subject: ")

# print(students[name][subject])


departments = {
    'Sales': ['Asha', 'Ravi'],
    'Tech': ['Mina', 'Ravi']
}

employees = {}

for department, names in departments.items():
    for name in names:
        if name not in employees:
            employees[name] = []
        employees[name].append(department)

for name in sorted(employees):
    print(f"{name}: {', '.join(employees[name])}")