# Access specifiers control who can access class data and methods.
'''
types of specifiers 
a . public 
b . protected  (_) 
c . private (__)

'''

# public 
class employee:
    def __init__(self):
        self.name = "rahul"

a = employee()
print(a.name)

# protected 
class employee2:
    def __init__(self):
        self._name = "rahul"

b = employee2()
print(b._name)

# private 
class employee3:
    def __init__(self):
        self.__name = "rahul"

c = employee3()
# print(c.__name)   not accessable  directly , will show error becouse its private  
'''  but can be accessed  indirectly by  below method'''
print(dir(c))
print(c._employee3__name)   # this is called name mangling  

'''
Name mangling is how Python changes private variable names to protect them.
__name python changes to this _classname__
 
'''