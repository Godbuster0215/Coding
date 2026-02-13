# To calculate the sum of the first n natural numbers




# sum = 0
# while (i<=n):
#     sum = sum + i
#     i = i+1

# print(sum)

# To count even and odd numbers in a list

list = [1,30,50,7,9,10,8,11]

even = 0
odd = 0

for l in list:
    if(1%2==0):
        even = even + 1
    else:
        odd = odd + 1

print("Odds", odd)
print("Even", even)


# To find the largest number in the list

list = [1,30,50,7,9,10,8,11]

largest = list[0]
for i in list:
    if i > largest:
        largest = i

print("Largest number is :", largest)