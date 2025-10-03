#Multilevel inheritance:

class Car:                      #class 1
    @staticmethod
    def start():
        print("car Started..")
       
    @staticmethod
    def stop():
        print("car stoped..")
        
class Toyotacar(Car):            #class 2
    def __init__(self, brand):
        self.name = brand
        
class Fortuner(Toyotacar):        #class 3
    def __init__(self, type):
        self.name = type
        
car1 = Fortuner("diesel")
car1.start()
print(car1.name)    



#multiple inheritance

class A:
    varA = "welcome to class A"
    
class B:
    varB ="welcome to class B"
    
class C:
    varC = "welcome to class C" 
    
class D(A,B,C):
    varD = "welcome to class D"
    
c1 = D() 
print(c1.varA)
print(c1.varB)
print(c1.varC) 
print(c1.varD)   

class E:
    varE = "welcome to class E"
    
class F:
    varF = "welcome to class F"
    
class G:
    varG = "welcome to class G"    
    
class H(E,F,G):
    varH = "welcome to class H"

c2 = H()
print(c2.varE)
print(c2.varF)
print(c2.varG)
print(c2.varH)        
    



#Super () class

class Bike:
    def __init__(self, type):
        self.type = type
    
    @staticmethod
    def start():
        print("The bike started..")
        
    @staticmethod
    def stop():
        print("The bike stopped..")  
        
class Royalenfield(Bike):
    def __init__(self, name, type):
        # Calling the parent class (Bike) constructor with the 'type' argument
        super().__init__(type)
        
        # Initializing the 'name' attribute
        self.name = name
        
        # Calling the static method start() from the Bike class
        Bike.start()
        
# Creating an instance of the Royalenfield class
bike1 = Royalenfield("Bullet", "petrol")

# Printing the type of the bike (which is inherited from the Bike class)
print(bike1.type)
print(bike1.name)


#classmethod:- A class method is bound to the class & receives the class as an implicit first arguments.
# NOTE:- static method can't access or modify class state & generally for utility.

class Person:
    name = "anonymous"
    
    @classmethod
    def changename(cls, name):
        cls.name = name
        
p1 = Person()
p1.changename("Aman kumar")   
print(p1.name)     
print(Person.name)


class Animal:
    def speak(self):
        return "I make sound"
    
class Dog(Animal):
    def speak(self):
        return "Bark"
    
animal1 = Animal()
dog1 = Dog()
print("Animal speaks:", animal1.speak())     
print("Dog speaks:",dog1.speak())   



class Employee:
    def __init__(self, name, salary):
     self.name = name
     self.salary = salary
     
    def display(self):
        return f"Name: {self.name}, Salary: {self.salary}"
    
class Manager(Employee):                                          #subclasss
    def __init__(self, name, salary, department):
        super().__init__(name, salary)
        self.department = department
        
        def display(self):
            return f"{super().display()}, department:{self.department}"
        
class Engineer(Employee):
    def __init__(self, name, salary, skillset):
        super().__init__(name, salary)                              #call the superclass constructor
        self.skillset = skillset
        
        
    def display(self):
        return f"{super().display}, Skillset: {','.join(self.skillset)}"
    
                                                                     #testing the class
    
    manager = Manager( "Raj", 60000, "HR")
    print(manager.display())  
    
    print("helloe world")
    
        
                               
              
                