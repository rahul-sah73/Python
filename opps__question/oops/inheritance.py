# Inheritance is an OOPS concept where one class uses the properties and methods of another class.
class Employee:
    def __init__(self , name  , id ):
        self.name = name 
        self.id = id 

    def showdetails(self):
        print(f"the name of employee whose id {self.id} is {self.name}")


class programer(Employee):
    def showlanguage(self):
        print("and works on python")
        super().showdetails()  # super key word

# e = Employee("rahul" , 1071)
# e.showdetails()
b = programer("luffy" , 39)
b.showdetails()
b.showlanguage()