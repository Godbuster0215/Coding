#Simple calculator using if-else

a = 8
b = 4
op = '/'

if op == '+':
    print(a + b)
elif op == '-':
    print(a - b)
elif op == '*':
    print(a * b)
elif op == '/':
    if b != 0:
        print(a / b)
    else:
        print("Division by zero error")
else:
        print("Invalid operator")