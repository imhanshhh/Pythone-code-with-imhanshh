#oop in python:-
#                To map  with real world scenarious, we started USEing object in code. This is called object orinted
#                programming.

#Class & Object in python :-
#                            Class is a blueprint for creating objects.
#class student:
#     name = "Rahul kumar"


#creating object (instance)
#S1= student()
#print(s1.name)

#example
class Car:
    # Constructor method to initialize the object
    def __init__(self, make, model, year):  
        self.make = make
        self.model = model
        self.year = year
        self.odometer_reading = 0  # Default value

    # Method to describe the car
    def describe_car(self):
        return f"{self.year} {self.make} {self.model}"

    # Method to update the odometer reading
    def update_odometer(self, mileage):
        if mileage >= self.odometer_reading:
            self.odometer_reading = mileage
        else:
            print("You can't roll back an odometer!")

    # Method to read the odometer
    def read_odometer(self):
        return f"This car has {self.odometer_reading} miles on it."


# Creating an object (instance) of the Car class
my_car = Car('Toyota', 'Corolla', 2021)

# Accessing the class methods and attributes
print(my_car.describe_car())  # Output: 2021 Toyota Corolla
my_car.update_odometer(15000)
print(my_car.read_odometer())  # Output: This car has 15000 miles on it.

class Student:
    name = "karan"
    def __init__(self, name, marks, grade): #parameterized constructors
        self.name= name
        self.marks= marks
        self.grade= grade
        print("adding new student database..")
s1 = Student("karan",78,"B")
print(s1.name, s1.marks,s1.grade) #karan output
s2 = Student("raj",98,"b")
print(s2.name,s2.marks,s2.grade)



class Circle:
    def __init__(self, radius):
        self.radius = radius
        
    def area(self):
        return (22/7) * self.radius **2
    
    def perimeter(self):
        return 2 * (22/7) * self.radius
        
c1 = Circle(21)
print(c1.area())
print(c1.perimeter())


class Employee:
    def __init__(self, role, dept, salary):
        self.role = role
        self.dept = dept
        self.salary = salary
        
    def showDeatails(self):
        print("role =", self.role)
        print("dept =", self.dept)
        print("salary =", self.salary)
        
class Engineer(Employee):
    def __init__(self, name, age):
        self.name = name
        self.age = age
        super().__init__("Engineer", "1t", "75,000")        
            
e1 = Engineer("raj", 23)
e1.showDeatails()

        