class Employee:
    a = 1

class programmer(Employee):
    b = 2

class manager(programmer):
    c = 3

o = Employee()  
print(o.a)
# print(o.b)  # this o.b and o.c will show error bcz employee isn't inheriating from programmer and manager 
# print(o.c)
o = programmer()
print(o.a , o.b)
# print(o.c) # this o.c will show error bcs this is not inheritating from manager 
o = manager()
print(o.a ,o.b , o.c)   # in this there is no any error bcz this manager class is inheritating from others 
