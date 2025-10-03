class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width
        
    def area(self):
        return self.length * self.width
    
    def perimeter(self):
        return 2 * (self.length + self.width)  # Fixed typo here
    
    def __str__(self):
        return f"Rectangle(length={self.length}, width={self.width})"
    
# Create an instance of Rectangle
rect = Rectangle(10, 3)

# Print the rectangle object
print(rect)       
# Print the area
print("Area:", rect.area())
# Print the perimeter
print("Perimeter:", rect.perimeter())  # Capitalized "Perimeter" for consistency


#armstrong Number

def is_armstrong(num):
    num_str = str(num)
    power = len(num_str)
    total = sum(int(digit)** power for digit in num_str)
    return total == num

number = 370
if is_armstrong(number):
    print(f"{number} is an Armstrong number.")
else:
    print(f"{number} is not an Armstrong number.")
    

def is_armstrong(num):
    num_str = str(num)
    power = len(num_str)
    total = sum(int(digit) ** power for digit in num_str)
    return total == num

number = 407
if is_armstrong(number):
    print(f"{number} is an armstrong number.")
    
else:
    print(f"{number} Is not an armstrong")    
    
    
    
    #conditional statment
    
x = 10
if x > 0:
    print("possitive")
    
elif x < 0:
    print("Negative")
    
else:
    print("zero")           
    
#dictionary

car = {
    "brand": "Toyota",
    "Model": "innova",
    "year": "1990"
}   
print(car["brand"])  
print(car["Model"])
print(car["year"])
print(car)

my_dict = {
    "A": 1,
    "B": 2,
    "c": 3,
    
}
print(my_dict.values())
print(my_dict.items())


#Nested dictionary

classroom = {
    "student1": {"name": "Ram", "age": 20},
    "student2": {"name": "Rahul", "age": 22},
    
}
print(classroom)

#empty dictionary

null = {}
print(null)

#using dict() constructor

person = dict(name = "Amit", age = 28, city = "Ludhiana")
print(person)

#updating dictionary

cloth = {
    "brand": "Zara",
    "Model": "Hoddies",
    "Buy" : 1220
}
cloth["brand"] = "Nike"
cloth["Buy"] = 150
print(cloth)


#tuple

numbers = (1,2,3,4,5)
print(numbers)

#nested tuple

nested_tuple = (1,2,(3,4),(5,6))
print(nested_tuple)

#list

person1 = [1,2,3,4]
print(person1)

#nested list

nested_list = [[1,2], [3,4], [5,6]]
print(nested_list)

#accessing elements in list

fruits = ["apple", "Mango", "orange"]
print(fruits[0])
print(fruits[2])

#modifying a list #also adding elements
brand = ["Gucci", "Louis vuitton","prada", "Dior"]
brand[1] = "Nike"
brand.append("H.M")
brand.remove("Gucci")
brand.pop()
print(brand)

def find_max(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c

# Example usage
max_number = find_max(10, 20, 15)
print("The maximum number is:", max_number)

def find_max(m,n,o):
    if m>= n and m >= o:
        return m
    elif n>= m and n>=o:
        return n
    else:
        return o
max_number = find_max(23,24,25)    
print("The maximum number is:", max_number)

#duplicates from a list
my_list = [1, 2, 2, 3, 4, 4, 5]
unique_list = list(set(my_list))
print("List after removing duplicates:", unique_list)

#map fucation 

def square(num):
    return num*num
#funcation

def myfun(m,n):
    return m+n
fun1 = myfun(6,8)
print(fun1)

#nested funcation

def outer(a,b):
    c = "c"
    
    def lnner():
        return a + b + c
    return lnner()
print(outer("a", "b"))

#arry
arr = [1,2,3]
print(arr)
#can be used as a stack
arr.append(4)
arr.append(2)
print(arr)
arr.pop()
print(arr)
arr.insert(5,6)
print(arr)
arr[0] = 0
arr[1] = 0
print(arr)



