class Employee():
    salary = 1000
    increament = 15
    @property 
    def salaryafterincreament(self):
        return (self.salary * (100 + self.increament) / 100 )
    
    @salaryafterincreament.setter
    def salaryafterincreament(self , salary):
        self.increament = ((salary/self.salary) -1)*100

e = Employee()
print(e.salaryafterincreament)

e.salaryafterincreament = 1300
print(e.increament)