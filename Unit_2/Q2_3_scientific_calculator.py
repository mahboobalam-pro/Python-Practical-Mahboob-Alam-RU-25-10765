# Name: Mahboob Alam
# Roll Number: RU-25-10765
# Unit: 2
# Question Number: 2.3

import math

class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""

history = []

def calculate():
    print("\nOperations: add, subtract, multiply, divide, power, sqrt, log, sin, cos, tan")
    operation = input("Operation: ").strip().lower()
    try:
        if operation in {"add", "subtract", "multiply", "divide", "power"}:
            a = float(input("First number: "))
            b = float(input("Second number: "))
            if operation == "add": result = a + b
            elif operation == "subtract": result = a - b
            elif operation == "multiply": result = a * b
            elif operation == "divide": result = a / b
            else: result = a ** b
        elif operation in {"sqrt", "log", "sin", "cos", "tan"}:
            a = float(input("Number (trigonometry uses radians): "))
            if operation == "sqrt":
                if a < 0: raise NegativeSqrtError("Cannot calculate square root of a negative number.")
                result = math.sqrt(a)
            elif operation == "log": result = math.log(a)
            elif operation == "sin": result = math.sin(a)
            elif operation == "cos": result = math.cos(a)
            else: result = math.tan(a)
        else:
            raise ValueError("Unknown operation.")
    except (ValueError, ZeroDivisionError, OverflowError, NegativeSqrtError) as error:
        print("Calculation error:", error)
    else:
        print("Result:", result)
        history.append((operation, result))
    finally:
        print("Audit status: calculation attempt completed.")

while True:
    calculate()
    again = input("Another calculation? (y/n): ").strip().lower()
    if again != "y":
        break

print("\nValid calculation history:")
for item in history:
    print(item)
