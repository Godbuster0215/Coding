def greet(*args):
    max = args[0]
    for i in args:
        if (i > max):
            max = i
    print(max)

greet(4, 5, 22, 21, 10, 15)