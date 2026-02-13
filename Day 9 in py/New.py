# Write a program to create a function add which will accept multiple arguments print the arguments passed to the function.


def add(*args):
    sum = 0
    for i in args:
        sum = sum + i
    print(sum)

# Function call 
add(10, 50)
add(50, 60)
add(40, 80)
add(70, 60)
add(45, 85)