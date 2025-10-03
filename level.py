#single inheritance

class Animal:
    def speak(srlf):
        print("Animal makes a sound")
        
class Dog(Animal):
    def bark(self):
        print("dog bark")

d = Dog()
d.speak()
d.bark()                


#single inheritance

class parents:
    def show(self):
        print("This is the parent class")
        
class child(parents):
    def display(self):
        print("This is child class")
        
c = child()
c.show()
c.display()  

#Multiple inheitance 

class father:
    def skill(self):
        print("Father: knowns carpentry")
        
class Mother:
    def skill2(self):
        print("Mother: knows painting")
        
class child (father, Mother):
    def skill3(self):
        print("child: learn coding")
        
#creating an object of child 

c = child()
c.skill()
c.skill2()
c.skill3()         

#Multilevel inheritance

class Grandparent:
    def method(self):
        print("Grandprents's method")
        
class parent(Grandparent):
    def method2(self):
        print("parents's method")
        
class child(parent):
    def method3(self):
        print("child's method")
        
cm = child()
cm.method()
cm.method2()
cm.method3()        
                              

             
    