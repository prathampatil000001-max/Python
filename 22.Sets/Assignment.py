# Sets in Python
# Problem 1 — Basic
# Problem Statement: Create a set from the given numbers and print it. Duplicate values should appear only once. Input: 4 2 4 7 Output: {2, 4, 7} (any order)

number={4,2,4,7}
print(number)

# Problem 2 — Basic
# Problem Statement: Given a set and a value, print True if the value is in the set; otherwise print False. Input:

# 1 3 5 7
# 5
# Output: True

set ={1,3,5,7}
print(5 in set)

# Problem 3 — Basic
# Problem Statement: Given a set and a value, add the value to the set and print the resulting set. Input:

# 2 4 6
# 8
# Output: {2, 4, 6, 8} (any order)
interger={2,4,6,}
interger.add(8)
print(interger)

# Problem 4 — Basic
# Problem Statement: Given a set and a value, remove the value if it is present. Print the resulting set. The value is guaranteed to be present. Input:

# 10 20 30 40
# 20
# Output: {10, 30, 40} (any order)
number={10,20,30,40}
number  .remove(20)
print (number)

# Problem 5 — Basic
# Problem Statement: Given a set, print the number of unique values in it. Input: red blue red green blue Output: 3
colours={"red","blue","red","green","blue"}
print(len(colours))

# Problem 6 — Intermediate
# Problem Statement: Given two sets, print their union: all values that appear in either set. Input:

# 1 2 3
# 3 4 5
# Output: {1, 2, 3, 4, 5} (any order)
a={1,2,3}
b={3,4,5}
print(a|b)
print(a.union(b))

# Problem 7 — Intermediate
# Problem Statement: Given two sets, print their intersection: values that appear in both sets. Input:

# 2 4 6 8
# 1 2 3 4
# Output: {2, 4} (any order)
A={2,4,6,8}
B={1,2,3,4}
print(A.intersection(B))
print(A & B)

# Problem 8 — Intermediate
# Problem Statement: Given two sets, print the difference of the first set minus the second set. Input:

# 1 2 3 4
# 3 4 5
# Output: {1, 2} (any order)

A={1,2,3,4}
B={3,4,5}
print(A-B)

# Problem 9 — Intermediate
# Problem Statement: Given two sets, print their symmetric difference: values that appear in exactly one of the sets. Input:

# 1 2 3 4
# 3 4 5 6
# Output: {1, 2, 5, 6} (any order)

A={1,2,3,4}
B={3,4,5,6}
print(A^B)
print(A.symmetric_difference(B))

# Problem 10 — Intermediate
# Problem Statement: Given a set and a list of values to remove, discard each value if present. Print the remaining set. Missing values must not cause an error. Input:

# 5 10 15 20
# 10 25
# Output: {5, 15, 20} (any order)
A={5,10,15,20}
B={10,25}
print(A-B)

# Problem 11 — Hard
# Problem Statement: Given two sets of student IDs, print the number of IDs that are in both sets. Input:

# 101 102 103 104 105
# 103 104 105 106
# Output: 3
A={101,102,103,104,105}
B={103,104,105,106}
resul=(A&B)
print(len(resul))

# Problem 12 — Hard
# Problem Statement: Given two sets, print the values that are in the first set but not the second, followed by the values in the second set but not the first. Print each set on its own line. Input:

# 1 2 3 4
# 3 4 5 6
# Output:

# {1, 2} (any order)
# {5, 6} (any order)

A={1,2,3,4}
B={3,4,5,6}
print(A-B)
print(B-A)

# Problem 13 — Hard
# Problem Statement: Given two groups of participants, print the number of unique participants who appear in either group. Input:

# Asha Ben Dev
# Ben Cara Dev Eli
# Output: 5

A={"Asha","Ben","Dev"}
B={"Ben","Cara","Dev","Eli"}
print(A.symmetric_difference(B))
print (len(A.symmetric_difference(B)))

# Problem 14 — Hard
# Problem Statement: Given a set of required skills and a set of a candidate's skills, print the missing required skills. Print an empty set if none are missing. Input:

# Python SQL Git
# Python Git HTML
# Output: {'SQL'}
A={"Python","SQL","Git"}
B={"Python","Git","HTML"}
print(A-B)

# Problem 15 — Hard
# Problem Statement: Given three sets, print the values that appear in exactly two of the sets. Each input set contains unique values. Input:

# 1 2 3 4
# 2 3 5
# 3 4 6
# Output: {2, 4} (any order)

A={1,2,3,4}
B={2,3,5}
C={3,4,6}

result=(A.intersection(B),A.intersection(C))
print( A.union(B, C))
print( A.symmetric_difference(B))
print(result)