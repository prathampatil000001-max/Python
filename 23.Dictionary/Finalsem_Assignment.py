# Q1. Count Letters
s = input("Enter text: ")

count = 0

for ch in s:
    if ch.isalpha():
        count += 1

print("Letters =", count)


# Q2. Count Digits and Spaces
s = input("Enter text: ")

digits = 0
spaces = 0

for ch in s:
    if ch.isdigit():
        digits += 1
    elif ch == " ":
        spaces += 1

print("Digits =", digits)
print("Spaces =", spaces)


# Q3. Find a Letter
s = input("Enter text: ").lower()
letter = input("Enter letter: ").lower()

count = 0

for ch in s:
    if ch == letter:
        count += 1

print("Count =", count)


# Q4. Count Vowels
s = input("Enter text: ")

count = 0

for ch in s:
    if ch.lower() in "aeiou":
        count += 1

print("Vowels =", count)


# Q5. Count Consonants
s = input("Enter text: ")

count = 0

for ch in s:
    if ch.isalpha() and ch.lower() not in "aeiou":
        count += 1

print("Consonants =", count)


# Q6. Check the Case of Letters
s = input("Enter product code: ")

upper = 0
lower = 0

for ch in s:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1

print("Uppercase =", upper)
print("Lowercase =", lower)


# Q7. Analyse a Signboard
s = input("Enter message: ")

vowels = 0
consonants = 0

for ch in s:
    if ch.isalpha():
        if ch.lower() in "aeiou":
            vowels += 1
        else:
            consonants += 1

print("Vowels =", vowels)
print("Consonants =", consonants)


# Q8. Inspect a Username
s = input("Enter username: ")

upper = 0
lower = 0

for ch in s:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1

print("Uppercase =", upper)
print("Lowercase =", lower)


# Section 2: Lists (Q9–Q16)
# Q9. Add Daily Sales
a = list(map(int, input().split()))

total = sum(a)

print("Total =", total)


# Q10. Count Even and Odd Numbers
a = list(map(int, input().split()))

even = 0
odd = 0

for n in a:
    if n % 2 == 0:
        even += 1
    else:
        odd += 1

print("Even =", even)
print("Odd =", odd)


# Q11. Count a Chosen Value
a = list(map(int, input().split()))
target = int(input())

count = a.count(target)

print("Count =", count)


# Q12. Find the Temperature Range
a = list(map(int, input().split()))

high = max(a)
low = min(a)

print("Highest =", high)
print("Lowest =", low)
print("Difference =", high - low)


# Q13. Busiest Day
a = list(map(int, input().split()))

maximum = max(a)
count = a.count(maximum)

print("Most visitors =", maximum)
print("Days =", count)


# Q14. Cheapest Ticket
a = list(map(int, input().split()))

minimum = min(a)
count = a.count(minimum)

print("Lowest price =", minimum)
print("Tickets =", count)


# Q15. Best Jump
a = list(map(int, input().split()))

maximum = max(a)
count = a.count(maximum)

print("Longest jump =", maximum)
print("Count =", count)


# Q16. Fastest Lap
a = list(map(int, input().split()))

minimum = min(a)
count = a.count(minimum)

print("Fastest time =", minimum)
print("Count =", count)


# Section 3: Sets (Q17–Q24)
# Q17. Remove Repeated Numbers
a = list(map(int, input().split()))

s = set(a)

print(*sorted(s))


# Q18. Count Different Cities
cities = input().split()

s = set(cities)

print("Cities =", len(s))


# Q19. Check a Seat Number
seats = set(map(int, input().split()))

n = int(input())

if n in seats:
    print("Booked")
else:
    print("Available")


# Q20. Count Repeated Scans
a = list(map(int, input().split()))

s = set()
repeat = 0

for n in a:
    if n in s:
        repeat += 1
    else:
        s.add(n)

print("Repeat scans =", repeat)


# Q21. Find Common Hobbies
a = set(input().split())
b = set(input().split())

common = a.intersection(b)

print("Shared hobbies =", len(common))


# Q22. Combine Two Guest Lists
a = set(input().split())
b = set(input().split())

guests = a.union(b)

print("Guests =", len(guests))


# Q23. Count Library Visitors
a = list(map(int, input().split()))

s = set(a)

print("Readers =", len(s))


# Q24. Check a Parcel
parcels = set(map(int, input().split()))

n = int(input())

if n in parcels:
    print("Ready")
else:
    print("Pending")


# Section 4: Dictionaries (Q25–Q30)
# Q25. Look Up a Mark
names = input().split()
marks = list(map(int, input().split()))

d = {}

for i in range(len(names)):
    d[names[i]] = marks[i]

name = input()

print(d.get(name, "Not found"))


# Q26. Check a Product
products = input().split()
prices = list(map(int, input().split()))

d = {}

for i in range(len(products)):
    d[products[i]] = prices[i]

name = input()

print(d.get(name, "Not found"))


# Q27. Update Stock
products = input().split()
stock = list(map(int, input().split()))

d = {}

for i in range(len(products)):
    d[products[i]] = stock[i]

name, quantity = input().split()
quantity = int(quantity)

d[name] += quantity

print(name, "=", d[name])


# Q28. Find the Top Scorer
names = input().split()
scores = list(map(int, input().split()))

d = {}

for i in range(len(names)):
    d[names[i]] = scores[i]

topper = max(d, key=d.get)

print("Name =", topper)
print("Score =", d[topper])


# Q29. Count Word Frequencies
words = input().split()

d = {}

for word in words:
    if word in d:
        d[word] += 1
    else:
        d[word] = 1

for word, count in d.items():
    print(word, "=", count)


# Q30. Count Votes
votes = input().split()

d = {}

for name in votes:
    if name in d:
        d[name] += 1
    else:
        d[name] = 1

candidate = input()

print("Votes =", d.get(candidate, 0))


# Section 5: Tuples (Q31–Q36)
# Q31. Read the Ends
a = tuple(map(int, input().split()))

print("First =", a[0])
print("Last =", a[-1])


# Q32. Unpack a Date
date = tuple(map(int, input().split()))

day, month, year = date

print("Day =", day)
print("Month =", month)
print("Year =", year)


# Q33. Slice a Tuple
a = tuple(map(int, input().split()))

b = a[:3]

print(b)


# Q34. Count a Size
sizes = tuple(map(int, input().split()))

n = int(input())

print("Pairs =", sizes.count(n))


# Q35. Find the First Position
a = tuple(map(int, input().split()))

n = int(input())

if n in a:
    print("Index =", a.index(n))
else:
    print("Index = -1")


# Q36. Check Delivery Times
a = tuple(map(int, input().split()))

minimum = min(a)

count = a.count(minimum)

print("Shortest time =", minimum)
print("Deliveries =", count)




a =tuple(map(int,input().split()))
n=int(input())
if n in a :
    print("Index=",a.index(n))
else:
    print("Index=-1")



