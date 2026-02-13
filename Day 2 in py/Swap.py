a=10
b=20
print("Before swapping", a,b)

c=a
a=b
b=c

print("After swapping", a,b)

a=a+b #30
b=a-b #10
a=a-b #20

print("After swapping", a,b)

a,b=b,a
print("After swapping", a,b)