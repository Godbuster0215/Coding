
num1 = int(input("Enter your number :"))
num2 = int(input("Enter your number :"))
op = input("Enter your operator :")

if op == "+":
    print("Result :", num1+num2)
elif op == "-":
    print("Result :", num1-num2)
elif op == "*":
    print ("Result :", num1*num2)
elif op == "/":
    print("Result :", num1/num2)
else:
    print("Invalid opertor")