# 3 Write a program to create a functions with accepts list as a parameter and iterate over the list.

def printList(list):
    for l in list:
        print(l, end = " ")

numbers = [1,2,3,4,5,6,7,8]
printList(numbers)

def printDict(dict):
    for k, v in dict.items():
        print(dict)

dict = {
    1: "Aiman",
    2: "Rayyan",
    3: "Rehan",
    4: "Shaihd"
}

printDict(dict)