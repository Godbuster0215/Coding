# wap to find the 3 largest number

a = int(input("Enter your number :"))
b = int(input("Enter your number :"))
c = int(input("Enter your number :"))

if (a>b) and (a>c):
    print("The largest number is :", a)
elif (b>a) and (b>c):
    print("The largest number is :", b)
else:
    print("The largest number is:", c)