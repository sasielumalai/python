

f=open("fruits.txt","w")#create manually in local of ur com ,"w"-write file
print(f)
content=f.read()#read file
print(content)

#write
f=open("fruits.txt","w")
f.write("bannana")#if u write in urfile , close it and see output in ur text file
f.close()


#read,write
f=open("fruits.txt","r+")
print(f.read())
#write-already wriiten gone this will display -overwriiten
f=open("fruits.txt","w")
f.write("hi\n")#\n -add val in next next line
f.close()

#append
f=open("fruits.txt","a")
f.write("orange\n")#\n -add val in next next line
f.close()

#read-line
f=open("fruits.txt","r+")
print(f.readline())

