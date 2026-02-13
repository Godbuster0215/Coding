# Write a program to table of n take n from user (for & while)

num = int(input("enter the number :"))

for i in range(1, 11):
    print(num, "*", i, "=", num*i)

num = int(input("Enter the number :"))
i = 1
while (i !=11):
    print(num, "*", i, "=",i * num)
    i = i + 1