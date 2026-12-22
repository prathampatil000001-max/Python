try:
    marks = int(input("Enter marks: "))
except ValueError:
    print("Invalid marks format")
else:
    print("Marks entered:", marks)