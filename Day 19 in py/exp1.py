# The event that occurs during the runtime of the program is known as excpetion.

num1 = int(input("Enter the number :"))
num2 = int(input("Enter the number :"))

try:
    div = num1/num2
    print(div)
except ZeroDivisionError:
    print("Divide by zero is not defined")