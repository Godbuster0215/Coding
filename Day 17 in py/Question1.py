# Function with default and keyword Arguments

def calculate_bill(amount, tax=5, discount=0):
    tax_amount = amount * tax / 100
    discount_amount = amount * discount / 100
    return amount + tax_amount - discount_amount

print(calculate_bill(1000))
print(calculate_bill(1000, discount=10))