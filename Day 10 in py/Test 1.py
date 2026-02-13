# Create a dictionary with 5 students names as keys and their marks as values. Print the dictionary


students = {
    "Rehan": 25,
    "Pratik": 45,
    "Rayyan": 50,
    "Aatif": 75,
    "Akif": 20
}

print(students)

# Write a program to access the value of a specific key in a dictionary.

print(f"Rehan grade is : {students['Rehan']}")


# Add a new key-value pair to an existing dictionary.

students['Shahid'] = 45
print(students)

# Update the marks of the student dictionary.

students["Rayyan"] = 75
print(students)

# Delete a key from a dictionary using del.

del students["Akif"]
print(students)

# Check whether the key exists in a dictionary or not.

key = "Rehan, Pratik, Rayyan, Aatif, Akif"

key = input("Enter the key :")
if key in students:
    print("Key exists in the dictionary.")
else:
    print("Key doesn't exists.")


# Write a program to print only keys and then only values of a dictionary

print("Keys in the dictionary :")
for key in students.keys():
    print(key)

print("\n Values in the dictionary :")
for value in students.values():
    print(value)

# Count the number of keys in a dictionary.

count = len(students)
print("Number of keys :", count)

# Merge two dictionary into one.

customer = {
    1: "Sohail",
    2: "Rehan",
    3: "Zara",
    4: "Abeer",
    5: "Maryam"
}

print(customer)

mereged = students | customer
print(mereged)

# Find the maximum and minimum value from a dictionary of numbers.

max = len(students)
print("Maximum value is:", max)
min = len(students)
print("Minimum value is :", min)