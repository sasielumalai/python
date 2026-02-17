

#exception
#compile time -because of syntax error-printt("iu")

#logical error-
a=10
b=20
print(a+a)

#runtime-error
a=int(input("a:")) #op=10
b=int(input("b:"))  #op=str ->this makee runtime ,for this exception is needed
print(a+b)


#exception
#eg-1
try: 
    a=int(input("a:")) 
    b=int(input("b:"))
    print(a+b)
except Exception:
    print("something")
    

#eg-2
try: 
    a=int(input("a:")) 
    b=int(input("b:"))
    print(a+b)
except Exception as e:
    print("something",e)

#eg-3
try: 
    a=int(input("a:")) 
    b=int(input("b:"))
    print(a/b)
except Exception as e:
    print("something",e)

#eg-4
try: 
    a=int(input("a:"))
except ValueError as e:
    print("Value Err:",e)

#eg-5
try: 
    a=int(input("a:"))
    b=int(input("b:"))
    c=int(input("c:"))
    print(c/a)
   
except ValueError as e:
    print("value  Err:",e)
except TypeError as e:
    print(" type Err:",e)


#eg-6
try: 
    a=int(input("a:"))
    b=int(input("b:"))
    c=(input("c:")
    print(c/a)
    print(d)
   
except ValueError as e:#a or b val str this error work                       
    print("value  Err:",e)
except TypeError as e: #b=3,c=str throw error
    print(" type Err:",e)
except Exception: #handle error
    print("Error ")
finally:
    print("done")#err present or not ,but this work









    
