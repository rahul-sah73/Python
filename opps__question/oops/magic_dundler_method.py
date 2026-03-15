class employee:
   
    def __init__(self,name):  
        self.name = name

# dunder method is that which use __###__ (double underscore on the both side)

    def __len__(self):   
        return len(self.name)
    
e = employee("rahul")
print(len(e))