name = input("Enter the name :")
age = (input("Enter the age :"))

f = open("data.txt", 'a')
f.write("Name:" +name+ "\t")
f.write("Age:" +age+ "\n")
f.close()