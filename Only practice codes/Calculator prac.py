# Create a calculator using functions

def add(n1, n2):
    print("Add =", n1+n2)

def sub(n1, n2):
    print("Sub =", n1-n2)

def mul(n1, n2):
    print("Mul =", n1*n2)

def div(n1, n2):
    print("Div =", n1/n2)


n1 = int(input("Enter a number :"))
n2 = int(input("Enter a number :"))
op = input("Enter the operator :")

match(op):
    case '+':
        add(n1, n2)
    case '-':
        sub(n1, n2)
    case '*':
        mul(n1, n2)
    case '/':
        div(n1, n2)
    case _:
        print("Error Occurs")