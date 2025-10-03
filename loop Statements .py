#write a program to print the Multiplication table of given number using a for loop

number = 5
print(f"Multiplication Table for{number}")
for i in range(1,11):
    print(f"{number}* {i} = {number*i}")
    
#write a program to display all the even numbers from a given list using a for loop.

number1 = [2,3,4,5,6,7,8,9,10,12]
print("Even number in the list")
for num in number1:
    if num %2 ==0:
     print(num)