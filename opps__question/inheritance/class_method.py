class Employee:
    a = 1
    @classmethod
    def show(self):
        print(f"the class attribute is {self.a}")
 
e = Employee()

a = 45          # this code will give 45 not 1 but abboide use @classmethod 
e.show()