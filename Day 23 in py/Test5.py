# Write a program to print reverse of a number take number from user

num = int(input("Enter your number :"))

rev = 0
while(num > 0):
    rem = num % 10
    rev = rev*10+rem
    num = num/10
print("Reverse number is :")