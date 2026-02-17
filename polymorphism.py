#polymorphism(many form)-function changed based on val
def add(a,b,c=0):
    print(a+b+c)

add(1,2)
add(1,2,3)#c-val update

#Q-1
class Animal:
    def sound(self):
        print(" animal sound")


class Dog(Animal):
    def sound(self):
        print("Dog sound")


class Bird(Animal):
    def sound(self):
        print("Bird sound")

s1=Dog()
s1.sound()#method override  of sound based on cls print method


b=Bird()
b.sound()

#Q-2
class shape:
    def area():
        return 0

class rectangle(shape):
    def area(self,l,b):
        return l*b

are=rectangle()
#are.area(10 --this won't work if function use return keyword,so print it
print(are.area(10,34))

#Q-3
class Person:
    def __init__(self,name):
        self.name=name

class Student(Person):
    def __init__(self,name,grade):
         super().__init__(name)
         self.grade=grade

    def display(self):
       
        print(self.name,self.grade)

s1=Student("sasi","A+")
s1.display()

#Q-4
class Vehicle:
    def start(self):
        print("vehicle started")

class Car(Vehicle):
    def start(self):
        print("car started")

s1=Car()
s1.start()

#Q-5
class Employee():
    def __init__(self,name,sal):
        self.name=name
        self.sal=sal

class Manager(Employee):
    def __init__(self,dept,name,sal):
        super().__init__(name,sal)
        self.dept=dept
    def manager(self):
        print(self.name,self.sal,self.dept)

m1=Manager("CSE","sasi","24000") #this call init method
m1.manager()

        
    


        
    


    
