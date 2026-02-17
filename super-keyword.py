class a:
    def __init__(self):
        print("A")

    
    def display(self):
        print("dis a")


class b(a):#inherit, constructor from a cls
    def __init__(self):
        super().__init__() #to call parent cls construcor use super keyword
        print("B")   
    
    def display(self):
        print("dis b")

class c(b,a):
    def __init__(self):
        super().__init__()#mul inherit ,call first para(b) cls con
        print("C")

    
    def display(self):
        print("dis c")



obj=c()#this call b cls con, if no con,then it call parent con
