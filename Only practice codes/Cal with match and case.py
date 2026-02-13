# Calculator with match and case

num1 = float(input("Enter first number :"))
op = input("Enter an operator :")
num2 = float(input("Enter second number :"))

match (op):
    case "+":
        print("Add =", num1+num2)
    case "-":
        print("Sub =", num1-num2)
    case "*":
        print("Mul =", num1*num2)
    case "/":
        print("Div =", num1/num2)
    case _:
        print("Invalid operator")