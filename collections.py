#list *****

#-ordered,changeble,allow duplicate,mul datatype val allow
a=[1,23,4]
print(a)
a.append(True)#add val at end
a.append("val")
a.append(4)
print(a)

#oper in specific loc
a=[12,34,12]
print(a[1])#print specifiv val with the use of index val,ind start with 0
print(a)
a.insert(0,11)#o-index,11-val
print(a)
a[1]=34#modify spec val
print(a)
a.pop(2)#to del val ,give it corresponding index val
print(a)
a.pop()#this empty pop del last val in list

#two-list
a=[1,2,3]
b=[2,3,4]
a.extend(b)
print(a)

#tuple ******

#-we can't add,remove,allow duplicate,diff datatype
a=(1,2,3,4)
#a[0]=10-->error , we cannot add,but we can change tuple to list that is typecasting,to per operation
b=list(a)
b.pop()#--remove
print(a)
print(b)

#set ******

#do not allow duplicate,any dt store,unordered,cannot modify but we can add
a={1,2,3,4}
a.add(10)#val not index
print(a)
a.remove(4)#val
print(a)
a.pop()#remove first element,because of ordered
print(a)


#dictionary *****
#do not allow dup val,key-val pair
a={"name":"EMC",
   "age":23,
   "address":"tvm",
   "stn":["vera","ree"]
   }
print(a["name"])
print(a)
print(a.keys())
print(a.values())
a["color"]="red"#add
a.update({"age":34})#update
a.pop("age")#del
del a["age"]#del
del a#del dic
a.clear()#clr val in dic


