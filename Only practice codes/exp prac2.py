

num = [1, 2, 3, 4, 5]

try:
    print(num[0])
    print(num[3])
    print(num[8])
except IndexError as e:
    print(e)