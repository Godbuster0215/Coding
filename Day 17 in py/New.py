# Pass the number of arguments and the print sum of it

def greet(*args):
    total = 0
    for a in args:
        total = total +a
        print("Sum is :" ,a)

greet(1+2+3+4+5)