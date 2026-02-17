#when iteration is unknown use while loop
i=0
while(i==0):
    print(i)
    i=i+1#to stop the iteration,only the condition is false,while will stop otherwise it will not
    
#Q-1
i=1
while(i<5):
    print(i)
    i=i+1#this is iteration,when it fail loop will stop


#Q-2
#10,20,...200
i=10
while(i<=200):
    print(i,end=",")
    i=i+10

#Q-3
#10 to 1
i=10
while(i>=1):
    print(i,end=",")
    i=i-1

#Q-4
#factorial--5!==5*4*3*2*1==120
fact=5
i=1

while(fact>=1):
    i=fact*i
    fact=fact-1
print(i)
    
    
    

    
    
