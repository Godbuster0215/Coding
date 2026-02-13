# Using of functions in list

a = {1, 2, 3, 4, 5}
b = {4, 5, 6, 7, 8}
c = {1, 2}

print(a.intersection(b))
print(a.union(b))
print(a.difference(b))
print(b.difference(a))
print(a.symmetric_difference(b))
print(c.issubset(a))
print(a.issubset(c))
print(c.isdisjoint(b))