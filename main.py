# calculator.py

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Division by zero is not allowed."
    return a / b


def calculator():
    print("=== Simple Calculator CLI App ===")
    print("Operations: +, -, *, /")
    print("Type 'exit' anytime to quit.\n")

    while True:
        # Get first number
        num1 = input("Enter first number (or 'exit'): ")
        if num1.lower() == "exit":
            print("Exiting calculator. Goodbye!")
            break

        # Ensure valid number
        try:
            num1 = float(num1)
        except ValueError:
            print("Invalid input! Please enter a number.")
            continue

        # Get operator
        operator = input("Enter operator (+, -, *, /): ")
        if operator.lower() == "exit":
            print("Exiting calculator. Goodbye!")
            break
        if operator not in ["+", "-", "*", "/"]:
            print("Invalid operator! Please use +, -, *, or /.")
            continue

        # Get second number
        num2 = input("Enter second number (or 'exit'): ")
        if num2.lower() == "exit":
            print("Exiting calculator. Goodbye!")
            break

        try:
            num2 = float(num2)
        except ValueError:
            print("Invalid input! Please enter a number.")
            continue

        # Perform calculation
        if operator == "+":
            result = add(num1, num2)
        elif operator == "-":
            result = subtract(num1, num2)
        elif operator == "*":
            result = multiply(num1, num2)
        elif operator == "/":
            result = divide(num1, num2)

        print(f"Result: {result}\n")


if __name__ == "__main__":
    calculator()

