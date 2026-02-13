
f = open("demo.txt", 'r')
txt = f.read()
print(txt)

count = 0
for char in txt:
    if char in 'Ss':
        count += 1
print("Number of s is :", count)