# Function Definition

def greet():
    print("Hello World")
    print("Welcome to Visual Labs")

# Function call

greet()
greet()

# Function without parameter

def add():
    n1 = int(input("Enter First number :"))
    n2 = int(input("Enter Second number :"))
    sum = n1 + n2
    print("Sum of the two given number is :", sum)

# Function call

add()

# Function def - with parameters

def add(n1, n2):
    sum = n1+n2
    print("Sum of the two given numbers is :", sum)

# Function call

add(200,300)
add(1000, 2131)

# Function def - with parameters - default values

def add(n1 = 0, n2 = 0):
    sum = n1+n2
    print("Sum of the two given number is :", sum)


# Function call
add(100, 200)
add(1000, 2131)
add()

# Multiply in functions

def multiply(n1, n2):
    return n1*n2


ans = multiply(12, 3)
print(ans)

print(multiply(100, 20))


# Function in we don't know the range

def add(*args):
    sum = 0
    for i in args:
        sum = sum + i
    print(sum)

add(1,2,3,4,5,6)
add(100, 2000, 300, 400)