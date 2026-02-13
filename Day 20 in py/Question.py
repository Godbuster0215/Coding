
f = open("b.txt", 'w')
f.write("This is a program of python.")


f = open("b.txt", 'r')
txt = f.read()
print(txt)

print(type(txt))
count=0
for char in txt:
    if char in 'aeiouAEIOU':
        count += 1
print("Number of vowels in a file is :", count)