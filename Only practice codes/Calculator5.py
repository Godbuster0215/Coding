import Calculator4 as c

n1 = int(input("Enter first number :"))
n2 = int(input("Enter second number :"))

print("Select operation : \n 1.Add\n 2.Substraction\n 3.Multiplication\n 4.Division\n 5.Square root")
choise = input("Enter choise(1/2/3/4/5): ")
match choise:
    case '1':
        print(c.add(n1, n2))
    case '2':
        print(c.sub(n1, n2))
    case '3':
        print(c.mul(n1, n2))
    case '4':
        print(c.div(n1, n2))
    case '5':
        print(c.squ(n1, n2))