# Write a program to print grade according take maks from user and calculate average

p = int(input("Enter the marks of physics :"))
c = int(input("Enter the marks of chemistry :"))
m = int(input("Enter the marks of maths :"))

avg = (p+c+m)

if avg <= 90:
    print("Passed with A+ Grade.")
elif avg <= 80:
    print("Passed with A Grade")
elif avg <= 70:
    print("Passed with B Grade")
elif avg <= 60:
    print("Passed with C Grade")
elif avg <= 50:
    print("Passed with d Grade")
elif avg <= 35:
    print("Passed with E Grade")
else:
    print("Failed!!")