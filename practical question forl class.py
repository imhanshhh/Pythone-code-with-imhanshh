#create a class and object
class Student:
    def __init__(self, name , roll_number):
        self.name = name
        self.roll_number = roll_number
        
        #create an object of the Student class
        
student1 = Student ("raj", 21)
print(student1.name)
print(student1.roll_number)
print(f"Name: {student1.name}, Roll number: {student1.roll_number}")

#example 2nd

class Car:
    def __init__(self, name , series):
        self.name = name
        self.sries = series
        
car1 = Car ("BMW", "12x")
print(car1.name, car1.sries)
print(f"Name: {car1.name} , series: {car1.sries}") 

#define method and class 

class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width
        
    def area(self):
        return self.length * self.width
    
rectangle1 = Rectangle (23,34)
print(rectangle1.area())
print(F"Area of the rectanglr: {rectangle1.area()}")


#use the __init__ method

class Ship:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year
        
        #create an object of the ship class
        
ship1 = Ship ("Tata group","corella", 2023)
print(f"name: {ship1.brand}, model: {ship1.model}, year: {ship1.year}")        


#inheritance

class Animal:
    def speak (self):
        print("I am an Animal")
        
class Dog(Animal):
    def speak(self):
         print("I bark")
         
         #uage
         
animal = Animal()
animal.speak()
dog = Dog()
dog.speak()


#polymorphism 

import math  # Import math module for more accurate pi value

class Circle:
    def __init__(self, radius):  # Corrected constructor name
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2  # Use math.pi for more accurate value

class Square:
    def __init__(self, side):  # Corrected constructor name
        self.side = side

    def area(self):
        return self.side ** 2

# Usage
shapes = [Circle(5), Square(4)]
for shape in shapes:
    print(f"Area: {shape.area()}")
    
    
    
    #magic method
    
class ComplexNumber:
    def __init__(self, real, imag):
        self.real = real
        self.imag = imag

    def __add__(self, other):
        # Adding corresponding real and imaginary parts
        return ComplexNumber(self.real + other.real, self.imag + other.imag)

    def __sub__(self, other):
        # Subtracting corresponding real and imaginary parts
        return ComplexNumber(self.real - other.real, self.imag - other.imag)

    def __str__(self):
        # String representation in the form "a + bi"
        return f"{self.real} + {self.imag}i"

# Usage
c1 = ComplexNumber(3, 4)  # Create the first complex number 3 + 4i
c2 = ComplexNumber(1, 2)  # Create the second complex number 1 + 2i

# Printing results using the overloaded operators
print(f"Addition: {c1 + c2}")  # 3+4i + 1+2i -> 4 + 6i
print(f"Subtraction: {c1 - c2}")  # 3+4i - 1+2i -> 2 + 2i


#class vs instance Variable

class Employee:
    organization = "Tata Moter"  #class variable
    
    def __init__(self, name):
        self.name = name
        
        #instance variable
        
emp = Employee("rahul")
print(f"Employee name: {emp.name}, organization:{Employee.organization}")   


class Client:
    company = "uber"
    
    def __init__(self, name):
        self.name = name
        
        #instanse variable
        
client1 = Client ("Mr sharma")
print(f"Client Name: {client1.name}, Company: {Client.company}")        



#static method

class MathOperations:
    @staticmethod
    def is_even(number):
        return number %2 ==0
    
print(MathOperations.is_even(10))
print(MathOperations.is_even(7))    
print(MathOperations.is_even(23))


#class relationship (Composition)

class Book:
    def __init__(self, title, pages):
        self.title = title
        self.pages = pages
        
class Author:
    def __init__(self, name):
        self.name = name
        self.books = []
        
    def add_books(self, book):
        self.books.append(book)
        
    def show_books(self):
        for book in self.books:
            print(f"Books: {book.title}, pages: {book.pages}")
            
author = Author("Twisted")
book1 = Book("1990", 23)

author.add_books(book1)

author.show_books()                            
         
