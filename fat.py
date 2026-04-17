# Simple Python Program for Jenkins Demo
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b

def main():
    print("=== Simple Calculator ===")
    
    a = 10
    b = 5

    print("Numbers:", a, b)
    print("Addition:", add(a, b))
    print("Subtraction:", subtract(a, b))
    print("Multiplication:", multiply(a, b))
    print("Division:", divide(a, b))

    print("\nLoop Example:")
    for i in range(1, 6):
        print("Iteration:", i)

    print("\nList Example:")
    numbers = [1, 2, 3, 4, 5]
    for num in numbers:
        print("Square of", num, "=", num * num)

    print("\nString Example:")
    text = "Jenkins Automation"
    print("Uppercase:", text.upper())
    print("Lower
