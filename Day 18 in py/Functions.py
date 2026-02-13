# Write a program to create a set of 5 numbers 1 to 5 then another set of numbers 4 to 8 show 7 functions of set.


a = {1, 2, 3, 4, 5}

b = {4, 5, 6, 7, 8}

c = {1, 2}

print(a.intersection(b))

print(a.union(b))

print(a.difference(b))

print(b.difference(a))

print(a.symmetric_difference(b))


print(c.issubset(a))

print(a.issuperset(c))

print(c.isdisjoint(b))