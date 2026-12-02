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