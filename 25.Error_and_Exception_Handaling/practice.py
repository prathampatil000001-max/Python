try:
    marks = int(input("Enter marks: "))
except ValueError:
    print("Invalid marks format")
else:
    print("Marks entered:", marks)



try:
    number = int(input("Enter a number: "))
    print(100 / number)
except ValueError:
    print("Invalid number")
except ZeroDivisionError:
    print("Cannot divide by zero")
finally:
    print("Operation completed")