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