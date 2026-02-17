#return

def painter():
    return "i am painter"
msg=painter() #store the return val in var then print it
print(msg)


#Q-5
s_uname="EMC"
s_pw="123"

un=input("un:")
pw=input("pw:")
def validate():
    if(s_uname==un and s_pw==pw):
        return True
    else:
        return False
a=validate()
print(a)

#Q-6

def add(n1,n2):
    return n1+n2
a=int(input("A:"))
b=int(input("B:"))
c=int(input("C:"))

ad=add(a,b)
print("a+b:",ad)
mul=ad*c
print("ad*c",mul)
#input()-->this is also inbuilt function
    
