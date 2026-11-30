from activity25 import numbers
from activity25 import sum
from activity25 import box
from activity25 import my_factorial
import os

while True:
    print("MINI MENU")
    print("Select an option: ")
    print("1 - Numbers\n2 - Sum\n3 - Box\n4 - My Factorial\n5 - Exit")
    choose = int(input("What is your choice? -->  "))

    if choose == 1:
        os.system("cls")
        print("Numbers")
        size = int(input("Input number size -->  "))
        numbers(size)
        continue

    elif choose == 2:
        os.system("cls")
        print("Sum")
        num1 = int(input("Input the first number? -->  "))
        num2 = int(input("Input the second number? -->  "))
        print("The sum is", sum(num1, num2))
        continue    

    elif choose == 3:
        os.system("cls")    
        print("Box")
        size = int(input("Input box size -->  "))
        box(size)
        continue    

    elif choose == 4:
        os.system("cls")
        print("My Factorial")
        number = int(input("Input number? -->  "))
        print("The factorial of", number, "is", my_factorial(number))
        continue    

    elif choose == 5:
        os.system("cls")
        print("SYSTEM EXIT")
        break

else:
    print("INVALID CHOICE")
       