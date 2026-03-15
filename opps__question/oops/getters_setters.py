class Myclass:
    def __init__(self , value):
        self._value = value

    def show(self):
        print(f"the 10 times value is {self.ten_value}")

    @property                    #----> THIS IS A GETTER  , THIS WHOLE FUNCTION IS A SETER 
    def ten_value(self):
        return 10* self._value
    
    @ten_value.setter                      #----> THIS IS A GETTER  , THIS WHOLE FUNCTION IS A GETER 
    def ten_value(self,newvalue):
        self._value = newvalue /10
    
    

obj = Myclass(10)
print(f"the given value is {obj._value}")
obj.show()

print("\nafter getter\n")
obj.ten_value = 69
print(f"now the value is {obj._value}")
obj.show()