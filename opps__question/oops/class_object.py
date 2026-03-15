class Person:
    name = "Rahul"
    occupation = "student"
    networth = 0
    def info(self):                                   # this is a method 
        print(f"{self.name} is a {self.occupation}")

a = Person()
b = Person()
b.name = "luffy"
b.occupation = "fullstack developer"
  
a.info()
b.info()

