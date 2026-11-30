#numbers
def numbers(size):
    for x in range(size):
        for y in range(size, 0, -1):
            print("*", end=" ")
        print() 

numbers(5)           
numbers(10)
numbers(20)

#SUM
def sum(x, y):
    return x+y

print(sum(5, 10))
print(sum(20, 10))
print(sum(5, 5))

#box
def box(size):
    for x in range(size + 1):
        for y in range(size + 1):
            if x == 0 or x == size or y == 0 or y == size:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()        

box(5)
box(5)


#myFactorial
def my_factorial(number):
    fact = 1
    for x in range(number, 0, -1):
        fact *= x
    return fact 

print(my_factorial(10))

