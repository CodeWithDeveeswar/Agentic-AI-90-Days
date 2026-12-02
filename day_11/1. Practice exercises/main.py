# Day 11 - Python Exception Handling

# Practice exercises

# Exercise 1 - Ask the user for two integers and safely divide the first by the second.

try:
    num1 = int(input("Enter first integer: "))
    num2 = int(input("Enter second integer: "))
    result = num1 / num2

except ValueError:
    print("Error: Please enter valid integers")

except ZeroDivisionError:
    print("Error: Cannot divide by zero")

else:
    print("Division result:", result)

print() # --------------------------------------------------------------------------------------

# Exercise 2 - Convert user input to int and handle invalid text.

try:
    num = int(input("Enter a number: "))

except ValueError:
    print("Error: Please enter a valid integer")

else:
    print("Successfully converted to integer:", num)

print() # --------------------------------------------------------------------------------------

# Exercise 3 - Access a dictionary key and provide a fallback message if it is missing.

config = {"model": "llama3"}

try:
    print(config["temperature"])

except KeyError:
    print("Error: 'temperature' key is missing")

print() # --------------------------------------------------------------------------------------

# Exercise 4 - Open a filename supplied by the user and handle FileNotFoundError.

filename = input("Enter the filename: ")

def read_prompt(path):
    try:
        with open(path, "r", encoding="utf-8") as file:
            return file.read()
        
    except FileNotFoundError:
        return None

content = read_prompt(filename)

if content is None:
    print("Error: File not found")

else:
    print("\nFile content:")
    print(content)

print() # --------------------------------------------------------------------------------------

# Exercise 5 - Create a function validate_temperature(value) that raises ValueError outside 0-2.

def validate_temperature(value):
    if not 0 <= value <= 2:
        raise ValueError("Temperature must be between 0 and 2")
    return value

try:
    temperature = float(input("Enter temperature: "))
    result = validate_temperature(temperature)

except ValueError as error:
    print("Error:", error)

else:
    print("Valid temperature:", result)

print() # --------------------------------------------------------------------------------------

# Exercise 6 - Create a list lookup function that catches IndexError.

def list_lookup(items, index):
    try:
        return items[index]

    except IndexError:
        return "Tool index is out of range"

tools = ["search", "calculator"]

print(list_lookup(tools, 5))

print() # --------------------------------------------------------------------------------------

# Exercise 7 - Write a function that uses else to print success only when parsing succeeds.

def parse_number():
    try:
        num = int(input("Enter a number: "))

    except ValueError:
        print("Error: Please enter a valid integer")

    else:
        print("Successfully parsed:", num)

parse_number()

print() # --------------------------------------------------------------------------------------

# Exercise 8 - Write a function that prints a cleanup message in finally.

def run_with_cleanup():
    try:
        number = int(input("Enter a number: "))
        result = 100 / number

    except ValueError:
        print("Error: Please enter a valid integer")

    except ZeroDivisionError:
        print("Error: Cannot divide by zero")

    else:
        print("Result:", result)

    finally:
        print("Cleanup complete")

run_with_cleanup()

print() # --------------------------------------------------------------------------------------

# Exercise 9 - Create ToolExecutionError and raise it for an unsupported tool.

class ToolExecutionError(Exception):
    pass

def run_tool(tool_name):
    if tool_name not in {"search", "calculator"}:
        raise ToolExecutionError(f"Unknown tool: {tool_name}")

try:
    run_tool("weather")

except ToolExecutionError as error:
    print("Tool failed:", error)

print() # --------------------------------------------------------------------------------------

# Exercise 10 - Build a structured tool response with ok/result/error keys.

def calculator_tool(a, b, operation):
    try:
        if operation == "divide":
            result = a / b

        elif operation == "add":
            result = a + b

        else:
            raise ValueError("Unsupported operation")

        return {
            "ok": True,
            "result": result,
            "error": None
        }

    except (ZeroDivisionError, ValueError) as error:
        return {
            "ok": False,
            "result": None,
            "error": str(error)
        }

print(calculator_tool(10, 5, "add"))
print(calculator_tool(10, 2, "divide"))
print(calculator_tool(10, 0, "divide"))
print(calculator_tool(10, 5, "multiply"))

# ----------------------------------------------------------------------------------------------

# Quick Quiz

""" 
    1. Which block contains risky code?

        Ans: A) try

    2. Which block runs only if try succeeds?

        Ans: B) else

    3. Which block normally runs whether success or failure occurs?

        Ans: C) finally

    4. What exception is raised by int("abc")?

        Ans: B) ValueError

    5. What exception is raised by 10 / 0?

        Ans: A) ZeroDivisionError

    6. Why prefer specific exceptions?

        Ans: B) Avoid hiding unrelated bugs

    7. What does raise do?

        Ans: B) Creates/propagates an exception

    8. What does raise ... from error provide?

        Ans: B) Chaining/context
        
    9. Is except Exception: pass a good default?

        Ans: B) No
        
    10. For files, what often provides automatic cleanup?

        Ans: A) with
"""
