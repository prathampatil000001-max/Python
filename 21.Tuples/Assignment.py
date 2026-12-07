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