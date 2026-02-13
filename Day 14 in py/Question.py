# Way to find the grade of a student accept the marks ofphy, chem and maths and calcuate the verage to find the grade.

Physics = int(input("Enter the marks of the student :"))
Chemistry = int(input("Enter the marks of the student :"))
Maths = int(input("Enter the marks of the student :"))

avg = (Physics+Chemistry+Maths)/3

if avg >= 90:
    print("A Grade")
elif avg >= 80:
    print("B Grade")
elif avg >= 75:
    print("B Grade")
elif avg >= 50:
    print("C Grade")
elif avg >= 40:
    print("D Grade")
elif avg >= 35:
    print("E Grade")
else:
    print("Failed in exams")