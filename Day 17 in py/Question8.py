# Create a function that safely divides two numbers and handles division by zero

def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Division by zero not allowed"
    
print(safe_divide(10, 0))

