class laptop:
   # price=0
    #ram=""
    
    def __init__(self):
        self.price=0
        self.ram=""
        self.processor=""
        
        processor=""
    def display(self):
        print("price",self.price)
        print("ram",self.ram)
        print("proc",self.processor)#self --specify current value
        
        
hp=laptop()#here we dont call function,but init automatically run,reason is constructor,so need to call the fun
#constructor-it is a function,it ***automatically called when object is created** for a cls, Eg:__init__ , allocate mem for cls based on cls size
#con-assign val for data mem***

hp.price=45677
hp.ram="8gb"
hp.processor="i7"

print(hp.price)

