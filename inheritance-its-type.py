#inheritance
#multiple inheritance**,pass one cls -Single inheritance
class dad:
    def phone(self):
        print("dad phone")

class mom:
    def sweet(self):
        print("mom sweet")


class son(dad,mom):#to access parent cls,write like this,mul inheritance
    def lap(self):
        print("son phone")

ram=son()
ram.phone()
ram.sweet()

#mul level inheritance***
class grandpa:
    def phone(self):
        print("dad pho")

class dad(grandpa):
    def sweet(self):
        print("mom phone")


class son(dad,grandpa):#to access parent cls,write like this,mul inheritance
    def lap(self):
        print("son phoneee")

ram=son()
ram.sweet()
daddy=dad()
daddy.phone()


#hierarchy inheritance
class dad:
    def money(self):
        print("grandpa cls")


class son1(dad):
    pass #create empty cls use pass


class son2(dad):
    pass #create empty cls use pass


class son3(dad):
    pass #create empty cls use pass

s2=son2()
s2.money()


#hybrid inheritance is commination of single.multiple,multilevel,hierarchy inherit

class dad:
    def money(self):
        print("money")

class land:
    def imp(self):
        print("land")


class son1(dad,land):
    pass 


class son2(dad):
    pass 


class son3(dad):
    pass 
s2=son2()
s2.money()


