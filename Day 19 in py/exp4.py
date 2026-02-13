

try:
    n1 = int(input("Enter the first number :"))
    n2 = int(input("Enter the second number :"))
    div = n1/n2

except ZeroDivisionError as e:
    print(e)
except ValueError as e:
    print(e)
except :
    print("An unexpeecte error occurred:")
else:
    print(div)
finally:
    print("Execusion completed.")