class TwoDvector:
    def __init__(self, i, j):
        self.i=j
        self.j=j
        
    def show(self):
        print(f"the vector is {self.i}i + {self.j}")
        
class ThreeDvector(TwoDvector):
    def __init__(self, i, j, k):
        super().__init__(i, j)  
        self.k = k
        
    def show (self):
        print(f"the vectoris {self.i}i +{self.j}j +{self.k}K")
        
a = TwoDvector(2,5)
a.show()
b= ThreeDvector(2,3,4)   
b.show()     
                      