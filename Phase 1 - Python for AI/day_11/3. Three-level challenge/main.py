# Day 11 - Python Exception Handling

# Three-level challenge

# Level 1 - Safe calculator

# Create divide(a, b). Catch ZeroDivisionError and always print "Calculation finished" in finally.

def divide(a, b):
    try:
        return a / b

    except ZeroDivisionError:
        return None

    finally:
        print("Calculation finished")

print(divide(10, 2))
print(divide(10, 0))

print() # -------------------------------------------------------------------------------------------

# Level 2 - Input + validation

# Ask the user for two numbers and an operation. 
# Handle invalid numeric input and unsupported operations. 
# Raise ValueError for unsupported operations.

try:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    operation = input("Enter operation (add/divide): ")

    if operation == "add":
        result = num1 + num2

    elif operation == "divide":
        result = num1 / num2

    else:
        raise ValueError("Unsupported operation")

except ValueError as error:
    print("Error:", error)

except ZeroDivisionError:
    print("Error: Cannot divide by zero")

else:
    print("Result:", result)

print() # -------------------------------------------------------------------------------------------

# Level 3 - Agent-style tool response

# Build run_calculator(a, b, operation) that returns a dictionary with keys: ok, tool, result, error.
# It should never expose a traceback to the caller, but it should preserve meaningful error text.

def run_calculator(a, b, operation):
    try:
        if operation == "add":
            result = a + b

        elif operation == "divide":
            result = a / b

        else:
            raise ValueError("unsupported operation")

        return {
            "ok": True,
            "tool": "calculator",
            "result": result,
            "error": None
        }

    except (ValueError, ZeroDivisionError) as error:
        return {
            "ok": False,
            "tool": "calculator",
            "result": None,
            "error": str(error)
        }

print(run_calculator(10, 5, "add"))
print(run_calculator(10, 0, "divide"))
print(run_calculator(10, 5, "multiply"))