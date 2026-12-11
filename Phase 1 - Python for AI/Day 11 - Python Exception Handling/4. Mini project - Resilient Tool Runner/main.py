# Day 11 - Python Exception Handling

# Mini project - Resilient Tool Runner

# Build a small program with two tools: calculator_tool and file_reader_tool. 
# The user chooses a tool and provides inputs. 
# Your runner should catch known errors, return structured success/failure dictionaries, 
# and use a final top-level handler so the program does not crash unexpectedly.

# Custom Exception
class ToolExecutionError(Exception):
    pass

# Calculator Tool
def calculator_tool(a, b, operation):
    try:
        if operation == "add":
            result = a + b

        elif operation == "divide":
            result = a / b

        else:
            raise ValueError("Unsupported operation")

        return {
            "ok": True,
            "tool": "calculator",
            "result": result,
            "error": None
        }

    except (ZeroDivisionError, ValueError) as error:
        return {
            "ok": False,
            "tool": "calculator",
            "result": None,
            "error": str(error)
        }

# File Reader Tool
def file_reader_tool(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            content = file.read()

        return {
            "ok": True,
            "tool": "file_reader",
            "result": content,
            "error": None
        }

    except FileNotFoundError as error:
        return {
            "ok": False,
            "tool": "file_reader",
            "result": None,
            "error": str(error)
        }

# Run Selected Tool
def run_tool():
    try:
        tool_name = input("Choose tool (calculator/file_reader): ")

        if tool_name == "calculator":
            a = int(input("Enter first number: "))
            b = int(input("Enter second number: "))
            operation = input("Enter operation (add/divide): ")

            return calculator_tool(a, b, operation)

        elif tool_name == "file_reader":
            filename = input("Enter filename: ")

            return file_reader_tool(filename)

        else:
            raise ToolExecutionError(f"Unknown tool: {tool_name}")

    except ToolExecutionError as error:
        return {
            "ok": False,
            "tool": tool_name,
            "result": None,
            "error": str(error)
        }

    except ValueError as error:
        return {
            "ok": False,
            "tool": "calculator",
            "result": None,
            "error": str(error)
        }

    except Exception as error:
        return {
            "ok": False,
            "tool": "unknown",
            "result": None,
            "error": str(error)
        }

# Top-Level Error Handling
try:
    result = run_tool()
    print(result)

except Exception as error:
    print("Unexpected error:", error)