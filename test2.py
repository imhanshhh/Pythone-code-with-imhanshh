class Account:
    def __init__(self, bal, acc):
        self.balance = bal
        self.account_no = acc
    
    def debit(self, amount):
        self.balance -= amount
        print("Rs.", amount, "was debited")
        print("Total balance =", self.get_balance())
    
    def credit(self, amount):
        self.balance += amount
        print("Rs.", amount, "was credited")
        print("Total balance =", self.get_balance())
                
    def get_balance(self):
        return self.balance

# Example usage
acc1 = Account(1000000, 12345)
acc1.debit(1000)
acc1.credit(5000)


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



class Book:
    def __init__(self, title, pages):
        self.title = title  # Initializes the title of the book
        self.pages = pages  # Initializes the number of pages in the book

class Author:
    def __init__(self, name):
        self.name = name  # Initializes the author's name
        self.books = []   # Initializes an empty list to store books

    def add_book(self, book):
        self.books.append(book)  # Adds a book object to the books list

    def show_books(self):
        for book in self.books:  # Iterates over each book in the books list
            print(f"Book: {book.title}, Pages: {book.pages}")  # Prints book details

# Usage
author = Author("George Orwell")  # Creates an Author object with name "George Orwell"
book1 = Book("1984", 328)         # Creates a Book object for "1984"
book2 = Book("Animal Farm", 112)  # Creates a Book object for "Animal Farm"
author.add_book(book1)            # Adds the book "1984" to the author's book list
author.add_book(book2)            # Adds the book "Animal Farm" to the author's book list
author.show_books()               # Displays the list of books with details


    
