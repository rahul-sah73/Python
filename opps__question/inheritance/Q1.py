class TwoDvector():
    def __init__(self , i , j):
        self.i = i
        self.j = j

    def show(self):
        print(f"your 2d vector is {self.i}i + {self.j}")

class ThreeDvector(TwoDvector):
    def __init__(self , i , j , k):
        super().__init__(i , j)
        self.k = k

    def show(self):
        print(f"your 3d vector is {self.i}i + {self.j}j + {self.k}k")


a = TwoDvector(1 , 3)
a.show()
b = ThreeDvector(1 ,4 ,7 )
b.show()