#POLYMORPHISM : OPERATOR OVERLOADING 
#                                   When the same is allowed to have different meaning according to the context.

class Complex:
    def __init__(self, real, imag):
        self.real = real
        self.imag = imag
        
    def showNumber(self):
        print(self.real,"i +", self.imag, "j")
        
    def __add__(self, num2):
        newReal = self.real + num2.real
        newImag = self.imag + num2.imag
        return Complex(newReal, newImag)
    
num1 = Complex(1,5)
num1.showNumber()

num2 = Complex(4,6)
num2.showNumber()

num3 = num1+num2
   
num3.showNumber()     


class Order:
    def __init__(self, order, price):
        self.order = order
        self.price = price
        
    def __gt__(self, odr2):
        return self.price > odr2.price
    
          
odr1 = Order("chips", 20)
odr2= Order("tea", 15)
print(odr1 > odr2)    #true    