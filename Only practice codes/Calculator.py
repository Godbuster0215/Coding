#Create an calculator

num1 = int(input("Enter first number :"))
op = input("Enter an operator :")
num2 = int(input("Enter second number :"))

if op == '+':
    print("Add =", num1+num2)
elif op == '-':
    print("Sub =", num1-num2)
elif op == '*':
    print("Mul =", num1*num2)
elif op == '/':
    print("Div =", num1/num2)
else:
    print("Invalid operator")