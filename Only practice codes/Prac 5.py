#Factorial of a number (e.g., 5!)

n = 5
fact = 1
i = 1
while i <= n:
    fact *= i
    i += 1
    print(fact)