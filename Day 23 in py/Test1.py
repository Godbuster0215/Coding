# Write a program to print fibonacci series till n tke n from user
num = int(input("Enter your number :"))

def fib(num):
    a, b = 0, 1
    while a < num:
        print(a, end = " ")
        a, b = b, a+b
    print()

fib(num)
