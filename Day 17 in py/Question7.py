# Write a function that remove duplicate elements from a list

def remove_duplicate(lst):
    return list(set(lst))

print(remove_duplicate([1, 2, 3, 4, 4]))