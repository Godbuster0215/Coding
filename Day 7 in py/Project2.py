#Simple student Grade management system

#Create a dictionary to store students names and their grades
students = {
    "Alice": 85,
    "Bob": 92,
    "Charles": 78,
    "Diana": 88
}

print("=== students Grade System ===\n")

#Display all students and grades
print("All Students and Grades")
print(students)
print()

#Access specific student grade
print(f"Alice's grade: {students['Alice']}")
print()

#Add a new student
students["Eve"] = 95
print("Added Eve with grade 95")
print(students)
print()

#Update a student's grade
students["Bob"] = 94
print("Update Bob's garde to 94")
print()

#Remove a student
del students["Charles"]
print("Removed charles from the system")
print(students)
print()

#Check is a student exists
if "Alice" in students:
    print("Alice is in system")
print()

#Get all students names
print("All student name:", list(students.values()))
print()

#Calculate average grade
total = sum(students.values())
average = total / len(students)
print("Average grade: {average:.2f}")