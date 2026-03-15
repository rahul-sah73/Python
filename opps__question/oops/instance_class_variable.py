'''
    Instance Variable
    Belongs to an object (instance).
    Each object has its own copy.
    Created using self.
'''
class person:
    companyname = "apple" # class variable 
    def __init__(self , name):
        self.name = name  # instance variable 
        self.age = 20  # instance variable 
        
    def person_info(self):
        print(f"Name : {self.name} \nage : {self.age} \nworks : {self.companyname}")

p1 = person("Rahul")
p1.person_info()

"""
    Class Variable
    Belongs to the class.
    Shared by all objects.
    Defined inside class, outside methods.
"""