fruits=["Apple","banana","mango","leomen"]
fruits.insert(2,"tiger")
print(fruits)

numbers=[10,20,30]
numbers.append([40,50,60,70])
print(numbers)
numbers.extend([40,50,60,70])
print(numbers)

names=["Pratham","Sachin","om","Kartik"]
names.remove("Kartik",)
print(names)


numbers = [10, 20, 30, 40]

del numbers[1]

print(numbers)


# numbers = [10, 20, 30]

# numbers.extend([40])

# print(numbers)

numbers = [30, 30, 20, 10]

print(numbers.count(10))  
print(numbers.index(20)) 

numbers.sort()
print(numbers)          

numbers.reverse()
print(numbers)          

fruits = ["apple", "banana", "mango"]

print("banana" in fruits)      # True
print("grapes" in fruits)      # False
print("grapes" not in fruits)  # True

names = ["Aarav", "Diya", "Kabir"]

if "Diya" in names:
    print("Name found")
elif"Aarav" in names:
    print("Aarav name is found ")
else:
    print("Name not found")



list1=["Arav","Diya","Kabir"]
name=input("Enter Your Name")

if name in list1:
    print("Duplicate Entry!!")
else:
    list1.append(name)
    print(name)

numbers = [10, 20, 30, 40, 50]

print(numbers[1:4])
# [20, 30, 40]

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print(matrix[0])     # [1, 2, 3]
print(matrix[1])     # [4, 5, 6]
print(matrix[0][0])  # 1
print(matrix[1][2])  # 6
print(matrix[2][1])  # 8

import copy
numbers=[30,20,[10,30],40]
newlist=numbers.copy()
newlist[1]=70
newlist[2] [0]=50
print(numbers)
print(newlist)


import copy

numbers = [30, 20, [10, 30], 40]

newlist = numbers[:]
newlist[1] = 70
newlist[2][0] = 50

print(numbers)
print(newlist)
