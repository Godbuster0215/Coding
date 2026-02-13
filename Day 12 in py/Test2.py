# 2 Create a dictionary with 5 key and value pair add 2 elements, delete 2 elements iterate over the dictionary.

students = {
    1: "Rayyan",
    2: "Rehan",
    3: "Sohail",
    4: "Aatif"
}
print(students)


# Add
students[5] = "Salman"
students[6] = "Akif"
print(students)

# delete

del students[2]
del students[3]
print(students)

# Iterate

for k,v in students.items():
    print(students)