#create student class that takes name & marks 0f 3 subjects as arguments in constructor then create a method to print the 
#average.

class Student:
    def __init__(self, name, marks1, marks2, marks3):
        self.name = name
        self.marks = [marks1, marks2, marks3]
    
    def average(self):
        return sum(self.marks) / len(self.marks)

    def print_average(self):
        print(f"{self.name}'s average marks: {self.average():.2f}")

# Example usage
student1 = Student("John", 85, 90, 78)
student1.print_average()

#inheritance

class Animal:
    def speak(self):
        print("Animal speaks")
        
class Dog(Animal):
    def speak(self):
        print("Dog bark")        
        
d = Dog()
d.speak()   
a = Animal()
a.speak()  


def is_armstrong(num):
    num_str = str(num)
    power = len(num_str)
    total = sum(int(digit)** power for digit in num_str)
    return total == num
    
    #example 
    
number = 153
print(is_armstrong(number))    




                
        


      