# Create a function which will accept two paramters and return the sum of it

def add():
    n1 = int(input("Enter first nunber :"))
    n2 = int(input("Enter second number :"))
    sum = n1 + n2
    print("Sum of the two given numbers is:", sum)

def multiply():
    n1 = int(input("Enter frist number :"))
    n2 = int(input("Enter second number :"))
    mul = n1*n2
    print("Mutiplication of the two given numbers :", mul)

def division():
    n1 = int(input("Enter first number :"))
    n2 = int(input("Enter second number :"))
    div = n1/n2
    print("Division of the two given numbers :", div)

def substraction():
    n1 = int(input("Enter first number :"))
    n2 = int(input("Enter second number :"))
    sub = n1-n2
    print("Substtraction of the two given numbers is :", sub)


# Function call

add()
multiply()
division()
substraction()