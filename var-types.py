#variable
class phone:
    char_type="C_TYPE"#common val use  cls var
    def __init__(self,brand,price):
        self.brand=brand # change val use instance var
        self.price=price
    def display(self):
        print("brand",self.brand)
        print("price",self.price)

phone.char_type="B_TYPES"#we can change cls var
        
phone_type=phone("lenevo",45000)
phone_type.display()

phone_type=phone("hp",55000)
phone_type.display()
    
#instance var-value change based on input
#constant val-use cls var like pi=3.14

