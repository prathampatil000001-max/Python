first = {}
second = dict()
person={"name":"Arun","age":18,1:"hii"}
person.update({"course":["Python",{"marks":92}]})
print(person["course"][1]['marks'])


person["AGE"]=23
print(person)
print(person.get("grade",))
print(person.get("grade","custom error "))
print(first)
print(second)


student={"virat":20,"Rohit":32,"Thala":7}
for key in student.items():
    print(key)

for key in student.values():
    print(student)