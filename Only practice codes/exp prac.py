# The event that occurs during the runtime of the program in known as exception.

num1 = int(input("Enter the first number :"))
num2 = int(input("Enter the second number :"))

try:
    div = num1/num2
    print(div)
except ZeroDivisionError:
    print("Divide by zero is not defined.")