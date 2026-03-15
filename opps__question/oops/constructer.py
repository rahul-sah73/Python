class Person:                   # this is a class 
    name = "Rahul"
    occ = "student"
    networth = 10

    def __init__(self , n , o):   # this is a costructor  and will run whenever i will create a objet
        # print("hey i am a person ")            # i.e if i will create 2 objects then this will and print 2X    ( it will get called )
        self.name = n
        self.occ = o

    def info(self):                                   # this is a method 
        print(f"{self.name} is a {self.occ} ")

a = Person("luffy" , "king of pirate ")               # this is creating a object 
b = Person("Zoro" , "strongest swordsman")

a.info()
b.info()




