

cet = {101, 102, 103, 104, 105}

jee = {101, 102, 103, 104, 109}

# Students onle cet

print(cet.difference(jee))

# Students only jee

print(jee.difference(cet))

# Both students

print(cet.union(jee))

# Either students

print(cet.symmetric_difference(jee))

# Overall students

print(cet.intersection(jee))