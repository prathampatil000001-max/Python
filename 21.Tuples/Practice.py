not_a_tuple = (10)
print(type(not_a_tuple))  # <class 'int'>

colors = "red", "green", "blue"
print(colors)
# ('red', 'green', 'blue')

fruits = ("apple", "banana", "mango", "orange")

print(fruits[0])   # apple
print(fruits[1])   # banana
print(fruits[3])   # orange

print(fruits[-1])  # orange
print(fruits[-2])  # mango

empty_tuple = ()
print(empty_tuple)