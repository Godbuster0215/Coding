# Practicing of factorial calculation in Python

num = int(input("Enter a number :"))

fact = 1

while (num >= 1):
    fact = fact*num
    num = num - 1

    print("Fact =", fact)