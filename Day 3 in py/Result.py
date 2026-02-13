p=int(input("Enter marks in physics"))
c=int(input("Enter marks in chemistry"))
m=int(input("Enter marks in maths"))

avg = (p+c+m)/3

if avg >= 95:
    print("O Grade")
elif avg >= 85:
    print("A Grade")
elif avg >= 75:
    print("B Grade")
elif avg >= 55:
    print("C Grade")
elif avg >= 35:
    print("Just pass")
else:
    print("Fail")