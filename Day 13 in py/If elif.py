# Check greater between three numbers

num1 = int(input("Enter First Number"))
num2 = int(input("Enter Second Number"))
num3 = int(input("Enter Third Number"))

if num1<num2 and num3:
    if num2>num1 and num2>num3:
        print(num2, "Is Greater Number")
    else:
        print(num3, "Is Greater Number")
else:
    print(num1, "Is Greater Number")