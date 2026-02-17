class laptop:
    char_type="B-TYPE"
    
    def __init__(self):
        self.price=0
        self.ram=""
        
    def  setPrice(self,price):
        self.price=price

    def getPrice(self):
        print(self.price)#where we use self in function this is called ***instance method

    @classmethod
    def changeType(cls):#where we use cls inside function called ***cls method
        cls.laptop="C_TYPE" #to use cls var ,use cls method
        print("change charger type")

    @staticmethod
    def info():
        print("static method")


hp=laptop()
hp.setPrice(10000)
hp.getPrice()

# hp.changeType()

laptop.changeType()#direct cls access @classmethod other throw error


# hp.info() ** we can't access this manner so use @staticmethod







    

