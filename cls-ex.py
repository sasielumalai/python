
#Q-1
class student:
    def __init__(self):
        self.name=""
        self.regnum=0
    def display(self):
        print("student name:",self.name)
        print("student regnum:",self.regnum)

student1=student()
student1.name="sasi"
student1.regnum=38
student1.display()

student2=student()
student2.name="saai"
student2.regnum=39
student2.display()


#Q-2
class fruit:
    def __init__(self,col):
        self.color=col

apple=fruit("black")
print(apple.color)


#Q-3
class teacher:
    def __init__(self,n,rn):
        self.name=n
        self.regnum=rn
    def display(self):
        print("name:",self.name)
        print("name:",self.regnum)
        
t1=teacher("sasi",38)
t1.display()

t2=teacher("re",67)
t2.display()

#Q-4
class cal:
    def __init__(self,a,b):
        self.n1=a
        self.n2=b
        

    def add(self):
        print("a",self.n1)
        print("b",self.n2)
        print("add:",self.n1+self.n2)
    def sub(self):
        print("a",self.n1)
        print("b",self.n2)
        print("sub:",self.n1-self.n2)

    def mul(self):
        print("a",self.n1)
        print("b",self.n2)
        print("mul:",self.n1*self.n2)
        
    def div(self):
        print("a",self.n1)
        print("b",self.n2)
        print("div:",self.n1/self.n2)
        

num=cal(10,20)
num.add()
num.sub()
num.mul()
num.div()

        


    
        

        
