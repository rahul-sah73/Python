# Static method = a method that belongs to the class, not to an object.

class math:
    def __init__(self , num):
        self.num = num

    def addtonum(self , n):
        self.num = self.num + n

    @staticmethod
    def add( a , b):
        return a + b
    
a = math(6)
print(a.num)
a.addtonum(6)
print(a.num)

print(math.add(7,2))  

'''
### Why these are static methods?

* They don't use `self`
* They don't access object data
* They are just **helpers logically grouped in a class**

If you want, I can also show how static methods differ from normal methods with an example.


'''