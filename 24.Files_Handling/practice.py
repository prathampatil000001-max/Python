file=open("output.text", "r", encoding="utf-8")
print(repr(file.readline()))
print(repr(file.readline))

with open("student.txt", "r", encoding="utf-8") as file:
    count = 0
    for line in file:
        if line.strip():
            count += 1
print(count)
