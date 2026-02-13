# create a set of 5 different numbers and print it.
set = {1,2,3,4,5}
print(set)

# Add an element to a set.

# Add

set.add("Aplha")
print(set)

# Remove an element to a set.

set.remove("Aplha")
print(set)

# Write a program to check whether an element exists in a set.

element = int(input("Enter the number :"))
if element in set:
    print("Number is exists in the set.")
else:
    print("Number does not exists in the set.")

# Find the union of two set

set2 = {4,5,6,7,8,9}
print(set | set2)

# Find the intersection of two sets

print(set&set2)