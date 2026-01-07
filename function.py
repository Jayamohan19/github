#without arg type
'''def num():
    a=int(input("enter a numer"))
    b=int(input("enter a numer"))
    c=a+b
    print("total", c)
num()'''



#with arg type

def num(a, b):
    c=a-b
    print(c)

num(12, 56)



#return type function

def num():
    name="raj"
    print("user name is ",name)
num()



def member(a,b=5):
    print(a,b)
member(4,88)


def factorial():
    p=4*4
    print(p)
factorial()

v=lambda a,b:a*b
print(v(2,3))


import datetime as tt
now=tt.datetime.today()
print(now)