
def sum(*num):
    total = 0
    for n in num:
        total += n
    print("The total sum is:", total)
sum(1, 2, 3)
sum(10, 20, 30, 40, 50)
sum(5, 15)