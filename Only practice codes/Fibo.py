#Fibonacci series

t1 = 0
t2 = 1

print(t1 , t2, end=" ")

i = 3

while(i <= 10):
    nt = t1 + t2
    print(nt, end=" ")

    t1 = t2
    t2 = nt
    i = i + 1
