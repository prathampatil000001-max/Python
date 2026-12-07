# Tuples in Python
# Problem 1 — Easy
# Problem Statement: Create a tuple containing the numbers 4, 7, and 9, then print the tuple. Input: No input. Output:

# # (4, 7, 9)

number=(4,7,9)
print(number)

# Problem 2 — Easy
# Problem Statement: Given a tuple of four colors, print its first and last elements. Input: ("red", "blue", "green", "yellow") Output:

# red
# yellow

colours=("red","blue","green","yellow")
print(colours[0])
print(colours[3])

# Problem 3 — Easy
# Problem Statement: Given a tuple of numbers, print the number of elements in it. Input: (12, 5, 8, 20, 3) Output:

# 5
numbers=(12,5,8,20,3)
print(numbers[1])

# Problem 4 — Easy
# Problem Statement: Given a tuple of fruits and a fruit name, print True if the fruit is in the tuple; otherwise print False. Input:

# ("apple", "mango", "pear")
# mango
# Output:

# True

fruits=("apple","mango","pear")
print("mango"in fruits)

# Problem 5 — Easy
# Problem Statement: Given a tuple of six numbers, print the elements from index 1 up to, but not including, index 4. Input: (2, 4, 6, 8, 10, 12) Output:

# (4, 6, 8)
interger=(2,4,6,8,10,12)
print(interger[1:4])

# Problem 6 — Intermediate
# Problem Statement: Given two tuples, join them in order and print the resulting tuple. Input:

# (1, 3, 5)
# (2, 4)
# Output:

# (1, 3, 5, 2, 4)
first_number=(1,3,5)
second_number=(2,4)
result=first_number +second_number
print(result)


# Problem 7 — Intermediate
# Problem Statement: Given a tuple and a number, repeat the tuple that many times and print the result. Input:

# ("ha", "ho")
# 3
# Output:

# ('ha', 'ho', 'ha', 'ho', 'ha', 'ho')
repitation =('ha','ha')
result=repitation*3
print(result)

# Problem 8 — Intermediate
# Problem Statement: Given a tuple of numbers and a target number, print how many times the target appears. Input:

# (5, 2, 5, 7, 5, 9)
# 5
# Output:

# 3

intergers=(5,2,5,7,5,9)
print(intergers.count(5))

# Problem 9 — Intermediate
# Problem Statement: Given a tuple of numbers, print the smallest, largest, and sum of its values, each on a separate line. Input: (14, 3, 9, 6) Output:

# 3
# 14
# 32

Given_numbers=(3,4,32)
print(min(Given_numbers))
print(max(Given_numbers))
print(sum(Given_numbers))


# Problem 10 — Intermediate
# Problem Statement: Given a tuple of a person's name, age, and city, unpack the values and print each on a separate line in that order. Input: ("Mina", 21, "Pune") Output:

# Mina
# 21
# Pune

address=("Mina",21,"Pune")
name,age,city=address
print(name)
print(age)
print(city)

# Problem 11 — Challenging
# Problem Statement: Given a tuple of numbers, print a new tuple with its elements in reverse order using slicing. Input: (3, 6, 9, 12, 15) Output:

# (15, 12, 9, 6, 3)
numbers=(15,12,9,6,3)
print(numbers[::-1])

# Problem 12 — Challenging
# Problem Statement: Given a tuple of numbers, unpack the first value, the middle values, and the last value. Print them on separate lines. The middle values must be printed as a list. Input: (10, 20, 30, 40, 50) Output:

# 10
# [20, 30, 40]
# 50

numbers=(10,20,30,40,50)
first,*middle,last=numbers
print(first)
print(middle)
print(last)

# Problem 13 — Challenging
# Problem Statement: Given a tuple of numbers and a value to find, print the index of the value's first occurrence. Input:

# (8, 4, 6, 4, 2)
# 4
# Output:

# 1
numbers=(8,4,6,4,2)
print(numbers.index(4))

# Problem 14 — Challenging
# Problem Statement: Given a tuple of numbers, create and print a new tuple with the value 25 added to its end. Do not change the original tuple in place. Input: (5, 10, 15, 20) Output:

# (5, 10, 15, 20, 25)

numbers=(5,10,15,20)
numbers=numbers+(25,)
print(numbers)

# Problem 15 — Challenging
# Problem Statement: Given two numbers, swap their values using tuple unpacking. Print the swapped values on separate lines. Input:

# 7
# 12
# Output:

# 12
# 7

a=7
b=20
a,b=b,a
print(a)
print(b)