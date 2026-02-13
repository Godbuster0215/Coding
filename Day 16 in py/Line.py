# Read line by line from a file

with open('write.txt', 'r') as file:
    for line in file:
        print(line.strip())