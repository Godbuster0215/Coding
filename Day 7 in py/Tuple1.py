tup = ((1,2,3), (4,5,6), (7,8,9))

print(tup)

print(tup[0])
print(tup[0][0])
print(tup[2][0])
print(tup[1][2])

for t in tup:
    for i in t:
        print(i, end=" ")
    print()

#Object assisgnment not allowed
tup[0][0] = 100