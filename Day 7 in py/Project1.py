#Using List - to store multiple grades
students_grades = [85, 92, 78, 95, 88, 76, 90]
print("Students Grades (List):", students_grades)
print("Average Grade:", sum(students_grades) / len(students_grades))
print("Highest Grade:", max(students_grades))
print("Lowest Grade:", min(students_grades))
print()

# USing Set - to find unique grades
unique_grades = set(students_grades)
print("Unique Grades (Set):", unique_grades)
print("Number of different Grades:", len(unique_grades))
print()

#Using Tuple - to start inmutable students info
students_info = ("Alice", 92, "Grade A")
print("Student Info(Tuple):", students_info)
print("Student Name:", students_info[0])
print("Student score:", students_info[1])
print("Student Grade:", students_info[2])
print()

#Combining all three
print("=== Summary ===")
grades_list = [85, 92, 78, 95, 88]
grades_set = set(grades_list)
top_student = ("Bob", max(grades_list), "Top preference")

print("All Grades:", grades_list)
print("Unique Grades:", grades_list)
print("Top student info:", top_student)