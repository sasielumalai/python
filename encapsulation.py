
#hide particular var ,function based on access-encapsulation
#access-modifier
#_->protected,__private(2underscore),
class company():
    def __init__(self):
        #self.com="go"-public
        #slef._com="go"-protected access by child cls
        self.__com="Goo"#private var -access within the cls

    def comp(self):#public func
        print(self.__com)

    

c1=company()
c1.comp()
