#cls->cls is a blue print --efficient,code minimal
#obj->store cls in var
class goa:
    name=""
    drink=""
    def party(self):#inside cls if u use function , inside function write self
      print("enjoy")
    def explore(self):
        print("beaches")

#to access cls,and its codes store  cls it one var
ramesh=goa()#object
suresh=goa()

#name
ramesh.name="ramesh"
print("name:",ramesh.name)
suresh.name="suresh"
print("name:",suresh.name)

#drink
ramesh.drink="yes"
print("drink:",ramesh.drink)
suresh.drink="No"
print("drink:",suresh.drink)

#access func
ramesh.party()
suresh.explore()

#Q-1
class laptop:
    price=0
    processor=""
    ram=""

hp=laptop()#object -we can access inside code
dell=laptop()

hp.price=45000
hp.processor="i7"
hp.ram="16gb:"

dell.price=50000
dell.processor="i8"
dell.ram="24gb:"

print(hp.price)
print(dell.price)
    






