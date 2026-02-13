tup = (1, (5,6,7), [100, 200, 300])

for t in tup:
    print(t)

# If tuple contains list then that list is mutable
# But tuple is still inmutable

tup[2][2] = 1000
print(tup)