# Write in a file

with open('name1.txt', 'a') as file:
    file.write('Hello, this is c2 file!')
    file.write('\n This is second line')
    file.write('\n This is third line.')
    print('content written to name.txt')