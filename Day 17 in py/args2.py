# Pass the 5 arguments and find the minimum

def greet(*args):
    min = args[0]
    for i in args:
        if (i < min):
            min = i
    print(min)
greet(5,8,7,6,4,2,3,4,1)
        