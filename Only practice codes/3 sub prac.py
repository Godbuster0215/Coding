# Check marks in 3 subjects

p = int(input("Enter marks in physics :"))
c = int(input("Enter marks in chemistry :"))
m = int(input("Enter marks in maths :"))

avg = (p+c+m) / 3

if avg >= 35:
    print("Pass")
else:
    print("Fail")