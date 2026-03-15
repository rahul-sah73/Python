class employee:
    company = "apple"
    def show(self):
        print(f"the company name is {self.company}")
 
    @classmethod
    def changecompany(cls  , newcompany ):
        cls.company = newcompany

e1 = employee()
e1.show()
e1.changecompany("google")
e1.show()
print(employee.company)

# here company of class is changed using the @classmehod , if we don't use this then it will change instaneous variable and there won't be any actual change in class variable

'''class method as alternative constructure '''

class person:
    def __init__(self , name , salary ):
        self.name = name 
        self.salary = salary 

# what is the input is in "rahul-123142" format 
string = "rahul-1299"
e1 = person(string.split("-")[0] , int(string.split("-")[1]))
print(e1.name)
print(e1.salary)

# this is good but  below is best   

class person:
    def __init__(self , name , salary ):
        self.name = name 
        self.salary = salary 

    @classmethod
    def fromstr(cls , string):
        return cls(string.split("-")[0] , string.split("-")[1])

string = "rahul-1299"
e1 = person.fromstr(string)
print(e1.name)
print(e1.salary)