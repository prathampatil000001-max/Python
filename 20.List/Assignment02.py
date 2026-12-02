# List Assignment::

# 1. First and Last Item
# Problem statement: Given a list of numbers, print its first and last items using indexing.
# Input:
# 5
# 12 7 19 4 25
# Output:
# First: 12
# Last: 25

n = int(input())
numbers = list(map(int, input().split()))

print("First:", numbers[0])
print("Last:", numbers[-1])

# 2. Find an Item by Position
# Problem statement: Given a list of colors and a position, print the color at that position. Positions start at 0.
# Input:
# 4
# red blue green yellow
# 2
# Output:
# green
n = int(input())
colors = input().split()
position = int(input())

print(colors[position])

# 3. Access from the End
# Problem statement: Given a list of foods, print the second item from the end using a negative index.
# Input:
# 5
# bread rice pasta soup salad
# Output:
# soup
n = int(input())
foods = input().split()

print(foods[-2])

# 4. Update a List Item
# Problem statement: Given a list of scores, a position, and a new score, replace the item at that position and print the list.
# Input:
# 4
# 60 75 80 90
# 1
# 85
# Output:
# [60, 85, 80, 90]
n = int(input())
scores = list(map(int, input().split()))
position = int(input())
new_score = int(input())
scores[position] = new_score
print(scores)

# 5. Get the First Three Items
# Problem statement: Given a list of numbers, use slicing to print its first three items.
# Input:
# 6
# 3 6 9 12 15 18
# Output:
# [3, 6, 9]
n = int(input())
numbers = list(map(int, input().split()))

print(numbers[:3])

# 6. Get Items from the Middle to the End
# Problem statement: Given a list of letters, use slicing to print items from index 2 through the end.
# Input:
# 5
# a b c d e
# Output:
# ['c', 'd', 'e']
n = int(input())
letters = input().split()

print(letters[2:])

# 7. Pick Every Second Number
# Problem statement: Given a list of numbers, use slicing with a step to print every second item, starting with the first.
# Input:
# 7
# 2 4 6 8 10 12 14
# Output:
# [2, 6, 10, 14]
n = int(input())
numbers = list(map(int, input().split()))

print(numbers[::2])

# 8. Reverse a List with Slicing
# Problem statement: Given a list of letters, use slicing to print the items in reverse order.
# Input:
# 5
# p y t h o
# Output:
# ['o', 'h', 't', 'y', 'p']
n = int(input())
letters = input().split()

print(letters[::-1])

# 9. Add a New Item
# Problem statement: Given a list of numbers and one more number, add the new number to the end with append() and print the list.
# Input:
# 3
# 5 10 15
# 20
# Output:
# [5, 10, 15, 20]

n = int(input())
numbers = list(map(int, input().split()))
new_number = int(input())
numbers.append(new_number)
print(numbers)

# 10. Add Several Items
# Problem statement: Given two lists of numbers, add all items from the second list to the first using extend().
# Input:
# 3
# 1 2 3
# 2
# 4 5
# Output:
# [1, 2, 3, 4, 5]
n = int(input())
list1 = list(map(int, input().split()))
m = int(input())
list2 = list(map(int, input().split()))
list1.extend(list2)
print(list1)

# 11. Count a Value
# Problem statement: Given a list of numbers and a target number, use count() to print how many times the target appears.
# Input:
# 6
# 4 2 4 7 4 9
# 4
# Output:
# 3
n = int(input())
numbers = list(map(int, input().split()))

target = int(input())

print(numbers.count(target))

n = int(input())
numbers = list(map(int, input().split()))

target = int(input())

print(numbers.count(target))

# 12. Sort Numbers
# Problem statement: Given a list of numbers, use the sort() method to arrange them from smallest to largest.
# Input:
# 5
# 8 3 10 1 6
# Output:
# [1, 3, 6, 8, 10]

n = int(input())
numbers = list(map(int, input().split()))
numbers.sort()
print(numbers)

# 13. Read a Nested List
# Problem statement: A nested list holds two rows of numbers. Print the number in the second row and first column.
# Input:
# 2 3
# 11 12 13
# 21 22 23
# Output:
# 21
rows, cols = map(int, input().split())
matrix = []
for i in range(rows):
    row = list(map(int, input().split()))
    matrix.append(row)

print(matrix[1][0])

# 14. Sum Each Matrix Row
# Problem statement: Given a 2 × 3 matrix, print the sum of each row on a separate line.
# Input:
# 2 3
# 1 2 3
# 4 5 6
# Output:
# 6
# 15

rows, cols = map(int, input().split())
matrix = []
for i in range(rows):
    row = list(map(int, input().split()))
    matrix.append(row)
for row in matrix:
    print(sum(row))

# 15. Add Two Matrices
# Problem statement: Given two 2 × 2 matrices, add numbers at matching row and column positions. Print the result matrix.
# Input:
# 2 2
# 1 2
# 3 4
# 5 6
# 7 8
# Output:
# 6 8
# 10 12

rows, cols = map(int, input().split())

matrix1 = []
matrix2 = []
for i in range(rows):
    row = list(map(int, input().split()))
    matrix1.append(row)
for i in range(rows):
    row = list(map(int, input().split()))
    matrix2.append(row)
for i in range(rows):
    for j in range(cols):
        print(matrix1[i][j] + matrix2[i][j], end=" ")
    print()