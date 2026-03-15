class Employee:
    company = "IYC"
    salary = 4567890
    def show(self):
        print(f"the name of the employee is {self.company}and the salary is {self.salary}")

class coder:
    language = "python"
    def printlanguages(self):
        print(f"out of all language your language is {self.language}")

class programmer(Employee , coder):
    company = "ITC INFOTECH"
    def showlanguages(self):
        print(f"the name is {self.company} and he is good with {self.language} languages and has salary of {self.salary}" )

a = Employee()
b = programmer()
b.show()
b.printlanguages()
b.showlanguages()