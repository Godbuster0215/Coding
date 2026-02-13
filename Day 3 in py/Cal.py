# Create an calculator

num1 = int(input("Enter a number :"))
op = input("Enter an operator :")
num2 = int(input("Enter second number :"))


match(op):
    case '+':
        print("Add =", num1 + num2)
    case '-':
        print("Sub =", num1 - num2)
    case '*':
        print("Mul =", num1*num2)
    case '/':
        print("Div =", num1/num2)
    case '_':
        print("Invalid operator")