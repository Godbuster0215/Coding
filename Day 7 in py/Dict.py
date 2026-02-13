#Dictionary always comes in key value pair

students = {
    1 : "Aiman",
    2 : "Lulua",
    3 : "Zoya",
    4 : "Taha",
    5 : "Zoya"
}

print(students)

for k,v in students.items():
    print(k,v)

# Add

students[6] = "Rehan"

# Update
students[3] = "Aatif"

del students[4]

print(students)