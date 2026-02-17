if(True):
   print("yes") #: ->important,give print stmt inside if and else
else:
   print("no")


#comparison operator(==)
print("win"=="Win")# op-->false

#eg:
job="yes"
if(job=="yes"):
    print("super")
else:
    print("it's ok")
    

#Ass-2
#Q-1
meghna=input("Enter value:") #it only blink output screen , write inside to see its ask value
if(meghna=="Died"):
    print("meets suriya divya")
else:
    print("meets suriya")


#Q-2
mark=int(input())
if(mark>35):
    print("pass")
else:
    print("fail")

#Q-3
income=int(input("income"))
if(income>7000):
        print("not eligible for scholarship")
else:

    print("scholarship available")

#to get rem
#this is give quotient
a=10
print(a/2)

#use (%) to get rem
b=20
print(b%2)

#Q-4
num=int(input("num:"))
#if(num/3 and num/5): wrong
if(num%3==0 and num%5==0):#binary operator -- and, or , not
    print("divisible")
else:
    print("not divisible")


#Q-5
a=int(input("num:"))
if(a%2==0):
    print("even")
else:
    print("odd")

#Q-6
score=int(input("score out of 100:")) #no elseif so use if --> we can write multiple times without else,but it check every if condition , but elif , else only run its corresponding block 
if(score<35):
    print("poor student")
#if(score>35 and score<70):
elif(score>35 and score<70):
    print("Avg std")
elif(score>70 and score<100):
    print("good std")   
#if(score>70):
else:
    print("invalid")

#Q-7
    a=int(input("a:"))
    b=int(input("b:"))
    c=input("add/sub/div/mul:")
    if(c=="add"):
        print("Add:",a+b)
    elif(c=="sub"):
        print("Sub:",a-b)
    elif(c=="div"):
        print("Div:",a/b)
    elif(c=="mul"):
        print("Mul:",a*b)
    else:
        print("Invalid")

   
#Q-8
    score=int(input("score per:"))
    if(score>=70):
        
        name=input("name:")
        dept=input("dept:")
        loc=input("loc:")
        print("eligible")
    else:
        print("not eligible")

#Q-9
        sal=int(input("sal:"))
        age=int(input("age:"))
        if(sal>=20000 or age<=25):
            loan=int(input("loan amount:"))
            if(loan<=50000):
                print("eligible")
            elif(loan>50000):
                print("max loan amount is 50000")
            else:
                print("invalid ")
        else:
            print("not eligible")


#Q-10
            s1=int(input("s1:"))
            s2=int(input("s2:"))
            s3=int(input("s3:"))
            s4=int(input("s4:"))
            s5=int(input("s5:"))
            avg=(s1+s2+s3+s4+s5)/5
            if(avg<35):
                print("Add cls required")
            else:
                print("you r good")
            

