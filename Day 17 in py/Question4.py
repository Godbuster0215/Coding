# Write a function that finds the maximum value from any number of arguments

def find_max(*args):
    return max(args)

print(find_max(10, 45, 23, 89, 12))