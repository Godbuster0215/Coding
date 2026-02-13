# Function n parameters

def greet(*args):
    for a in args:
        print(a)

greet(1, 2, 3, 4, 5)