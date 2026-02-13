# create an list and count its value



def count(ls):
    element = input("Enter the value :")
    count=0
    for i in ls:
        if i == element:
            count += 1
    print(element, "is", count, "times in list")




count (["apple", "banana", "orange", "apple", "banana", "orange", "apple", "banana", "orange", "apple", "banana", "orange"])