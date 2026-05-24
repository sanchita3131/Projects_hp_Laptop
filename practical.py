'''lst=[1,2,3,4]
lst2=[4,5,6,7]
lst_frozen=frozenset(lst)
lst_frozen2=frozenset(lst2)
print("Frozen list 1:\n",lst_frozen)
print("Frozen list 2:\n",lst_frozen2)
print("Union of the lists:",lst_frozen.union(lst_frozen2))'''

'''
#Dictionary
student = {
    "name": "Tanya",
    "age": 20,
    "course": "AI & Data Science",
    "grade": "A",
}
print("Original Dictionary",student)
'''

'''for key,value in student.items():
    print(key,":",value)'''

'''for i in student:
    print(i,end=":")
    print(student[i])'''

'''student.update({"Hobby":"Singing"})
print("Updated dictionary:",student)'''

#Functions
'''def add(a,b):
    return a+b

print(add(3,5))'''

'''def datatype(data):
    print("Data type:",type(data))
    print("Length of the Data:",len(data))
    for i in data:
        print(i)

print(datatype({'a':1,'b':2,'c':3}))'''

'''def addition(a,b):
    print(a)
    print(b)
    c=a+b
    print(c)
addition(5,6)'''

'''def add(a,b=5):
    return a+b

print(add(10))'''

'''def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def multi(a,b):
    return a*b
def div(a,b):
    if b==0:
        return "zero div"
    else:
        return a/b
a=int(input())
b=int(input())
choice=int(input("enter choice:"))
if choice==1:
    print(add(a,b))
elif choice==2:     
    print(sub(a,b))
elif choice==3:
    print(multi(a,b))
elif choice==4:
    print(div(a,b))
else:
    print("invalid choice")'''

'''
def fun(*a):
    return sum(a)

print(fun(1,2,3,4))'''

'''
def new(**a):
    print(a)
    print(type(a))
    return sum(a.values())

print(new(a=1,b=2,c=3))
'''

'''hello=lambda a:a>15
print(hello(9))
numbers=[10,20,30,40]
result=print(list(filter(hello,numbers)))'''

'''cars=['Porche','BMW','Rolls Royace','Mustang GT']

for index,car in enumerate(cars):
    print(f"Index {index}:{car}")'''

'''import datetime as dt
s=dt.datetime.now()
print(s.year)

import calendar
print(calendar.month(2025,7))
print(calendar.isleap(2024))
print(calendar.calendar(2024))'''

#Exception Handling
a=input('Enter a number:')
b=input('Enter another number:')
try:
    c=(a/b)
    print(c)
except ZeroDivisionError:
    print("Enter another value for b")
except TypeError:
    print('Check whether the datatype is integer for both a and b')





