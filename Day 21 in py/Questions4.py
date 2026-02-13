# Write a program to demonstrate ZeroDivisionError

n1 = int(input("Enter the first number :"))
n2 = int(input("Enter the second number :"))

try:
    div = n1/n2
    print(div)
except ZeroDivisionError:
    print("Divide by zero is not divide.")