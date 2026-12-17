# import csv
# total=0
# count=0


# with open('output.csv', 'r', encoding='utf-8', newline='') as file:
#    reader=csv.DictReader(file)
#    for row in reader:
#       marks=int(row['marks'])
#       total+=marks
#       count+=1
#       if marks>=80:
#          print(row['name'])
# print('Total',total)
# if count>0:
#    print("Average:-",total/count)
# else:
#    print("No student records")
         
# def fibonacci(n):
#    if n==0:
#         return 0
#    elif n==1:
#        return 1
#    else:
#        return fibonacci(n-1)+fibonacci(n-2)

# numbers=int(input("ENTER A NUMBER :-"))
# for i in range (numbers):
#     print(fibonacci(i), end="")

# numbers=int(input("ENTER A NAME;-"))
# a=0
# b=1
# for i in range(numbers):
#     print(a,end="")
# c=a+b
# a=b
# b=c

text=input("Entaer a palindrone:-")
reverse=text[::-1]
if text==reverse:
    print("palindrone")
else:
    print("Not a palandrone")