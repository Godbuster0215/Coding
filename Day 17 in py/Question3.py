# Create a function is_even() and use it inside another function to count even numbers in list

def is_even(n):
    return n % 2 == 0

def count_even(numbers):
    count = 0
    for n in numbers:
        if is_even(n):
            count = count + 1
    return count
print(count_even([1, 2, 3, 4, 6]))