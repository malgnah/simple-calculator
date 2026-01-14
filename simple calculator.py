# functions
def add(a, b):
    return a + b
def subtract(a, b):
    return a - b
def multiply(a, b):
    return a * b
def divide(a, b):
    if b == 0:
        return "math error"
    else:
        return a / b
# display
x = int(input("Enter first number: "))
y = int(input("Enter second number: "))
print("\nChoose the operation you want:")
print("1.addition")
print("2.subtraction")
print("3.multiplication")
print("4.subtraction")
num = int(input("\nEnter 1/2/3/4: "))
if num == 1:
    print('\nresult:', add(x, y))
elif num == 2:
    print('\nresult:', subtract(x, y))
elif num == 3:
    print('\nresult:', multiply(x, y))
elif num == 4:
    print('\nresult:', divide(x, y))