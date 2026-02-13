# Convert user input into an integer and handle invalid input.

try:
    num = int(input("Enter the number :"))
except ValueError as e:
    print(e)
finally:
    print("Excecusion completed.")




