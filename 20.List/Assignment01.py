#01] Create a list of five numbers and print the first and last elements.
numbers = [1, 2, 3, 4, 5]
print("First element:", numbers[0])

# 02]Create a list of five names. Update the second name.
names = ["Alice", "Bob", "Charlie", "David", "Eve"]
names[1] = "Robert"
print("Updated list of names:", names)

# 03] Traverse a list of numbers using a for loop and print each number.
for num in numbers:
    print(num)

# 04]Add an element using append(), insert(), and extend(). Observe the difference.  
numbers.append(6)
print("After append:", numbers)

numbers.insert(2, 10)
print("After insert:", numbers)

numbers.extend([7, 8, 9])
print("After extend:", numbers)

# Remove an element using remove() and pop().
numbers.remove(10)
print("After remove:", numbers)

# 06]Check whether a given value exists in a list using in.

value = 3
if value in numbers:
    print(f"{value} exists in the list.")
else:
    print(f"{value} does not exist in the list.")

# 07]Find the length of a list without manually counting its elements.
length = len(numbers)
print("Length of the list:", length)


# 08]Given a list of ten numbers, print the first five elements using slicing.

first_five = numbers[:5]
print("First five elements:", first_five)


# 09]Given a list, print every second element using slicing.
every_second = numbers[1::2]
print("Every second element:", every_second)

# 10]Reverse a list using slicing without changing the original list.
reversed_numbers = numbers[::-1]
print("Reversed list:", reversed_numbers)   

#11] Create a nested list containing three rows of three numbers. Print the middle element.
nested_list = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print("Middle element:", nested_list[1][1])

# 12] Traverse a 2D list using nested loops and print it in row-and-column format.
print("2D List in row-and-column format:")
for row in nested_list:
    for element in row:
        print(element, end=" ")
    print()


# 13] Create a 2 × 2 matrix and calculate the sum of all its elements.
matrix = [[1, 2], [3, 4]]
total_sum = sum(sum(row) for row in matrix)
print("Sum of all elements in the matrix:", total_sum)

# 14] Create two 2 × 2 matrices and add them using nested loops.
matrix1 = [[1, 2], [3, 4]]
matrix2 = [[5, 6], [7, 8]]
result_matrix = [[0, 0], [0, 0]]

for i in range(2):
    for j in range(2):
        result_matrix[i][j] = matrix1[i][j] + matrix2[i][j]

print("Resultant matrix after addition:")
for row in result_matrix:
    for element in row:
        print(element, end=" ")
    print()
