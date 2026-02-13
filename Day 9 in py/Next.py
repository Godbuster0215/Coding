# Write a program to create a dictionary with key value pair and iterate to it
# Add two elemenets update 2 elements and delete 1

customers = {
    1: "Rayyan",
    2: "Shaihd",
    3: "Rehan",
    4: "Aatif",
    5: "Pratik"
}

print(customers)

for k,v in customers.items():
    print(k,v)

# Add

customers[6] = "Ali"
customers[7] = "Ayesha"

# Update 

customers[4] = "Fahad"
customers[2] = "Akif"

del customers[1]

print(customers)