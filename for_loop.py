




for emp in "Apple":
    print(emp)

for i in range(5): # index value start with 0 in pro-lang
    print(i)
for i in range(1,5):#Don't print range-last value not print,here(5)
    print(i)

for i in range(1,5):#i is index , 1,2 -index value,emc-original value
    print("emc")

  

#2 table
for i in range(1,11):
    print(i,"*2=",i*2)



#Q-1
    a=int(input())
    b=int(input())
    for i in range(a,b):
        print(i)

#Q-2
for i in range(1,10):
        if(i%2==0):
            print(i)
#Q-3
count=0
for i in range(1,10):
    if(i%2==0):
        count=count+1
print(count)

#Q-4
count1=0
count2=0
for i in range(1,11):
    if(i%2==0):
        count1=count1+1
    else:
        count2=count2+1
print(count1)
print(count2)

#Q-5
count=0
for i in range(1,100):
    if(i%3==0 and i%5==0):
        count=count+1
print(count)

#Q-6
sum=0
for i in range(1,6):
    sum=sum+i
print(sum)

#Eg
#list
list=[1,2,3,4]
for i in list:
    print(i)

#add value in list ->use append
a=[]
a.append(10)
a.append(20)
b=int(input("b:"))
a.append(b)
print(a)

#Q-7
#get 10 input from user
count=0
a=[]#syntax for list
print("enter ten numbers");
for i in range(10):
    b=int(input("Enter num:"+str(i+1)))#index starts with 0 so add 1 ,we cannot ass str ,int like i--so typecast the i into str
    a.append(b)
    count=count+1
print(a)

sum=0
for i in a:
    sum=sum+i
    avg=sum/count
print(sum)
print(avg)

#Q-8
sum=0
for i in range(7):
    print(" natural number is:",i)
    sum=sum+i
print(sum)
#Q-9
for i in range(1,6):
    print("Number is:",i,"cube of the ",i,"is:",i*i*i)




    

        
        
        
        
