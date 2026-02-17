
#Q-1
def add():
    a=int(input("a:"))
    b=int(input("b:"))
    c=a+b
    print(c)
add()#func call is important ,then only inside function code will run,dont call function before def

def mul():
    a=int(input("a:"))
    b=int(input("b:"))
    c=a*b
    print(c)
mul()

def div():
    a=int(input("a:"))
    b=int(input("b:"))
    c=a/b
    print(c)
div()

def sub():
    a=int(input("a:"))
    b=int(input("b:"))
    c=a-b
    print(c)
sub()

#Q-2

def findevenodd(num):
    if(num%2==0):
        print("even")
    else:
        print("odd")
a=int(input("a:")) #get input from user and pass it to function
findevenodd(a)

#Q-3
def findpassorfail(num):
    if(num>=35):
        print("pass")
    else:
        print("fail")
b=int(input("b:"))
findpassorfail(b)

#Q-4
def printrange(a,b):
    for i in range(a,b):
        print(i)
a=int(input("A:"))
b=int(input("B:"))
printrange(A,B)





    




