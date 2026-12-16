number={10,20,30,40,50,60}
number. update("90")
number.remove(30)
number.discard(77)
number.pop()
number.clear()
print(number)
print(number)

A = {1, 2, 3, 4}
B = {3, 4, 5}
print(A | B)
print(A.union(B))
# {1, 2, 3, 4, 5} (order may vary)

print(A & B)
print(A.intersection(B))
# {3, 4} (order may vary)

print("Prime numbers from 1 to 100:")

for number in range(1, 101):
    if number < 2:
        continue

    is_prime = True

    for i in range(2, number):
        if number % i == 0:
            is_prime = False
            break

    if is_prime:
        print(number)


text = "aabcca"
character_count = {}

for character in text:
    if character in character_count:
        character_count[character] += 1
    else:
        character_count[character] = 1

print(character_count)

fruits = {"apple", "pear"}
fruits.add("mango")
fruits.add("apple")
print(fruits)  # Contains apple, pear, and mango