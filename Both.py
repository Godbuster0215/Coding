# Copy the content of on file to another file
with open('name.txt', 'r') as file:
    content = file.read()


with open('c3.txt', 'w') as file:
    file.write(content)
    print('content copied to c3.txt')