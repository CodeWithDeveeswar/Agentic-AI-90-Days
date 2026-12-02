# Day 11 - Python Exception Handling

# Mini project - Resilient Tool Runner

# Custom Exception
class ToolExecutionError(Exception):
    pass

# Calculator Tool
def calculator_tool():
    try:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        operation = input(
            "Enter operation (add/subtract/multiply/divide): "
        ).lower()

        if operation == "add":
            result = a + b

        elif operation == "subtract":
            result = a - b

        elif operation == "multiply":
            result = a * b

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

    except (ValueError, ZeroDivisionError) as error:
        return {
            "ok": False,
            "tool": "calculator",
            "result": None,
            "error": str(error)
        }

# File Reader Tool
def file_reader_tool():
    filename = input("Enter filename: ")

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

# Stretch Goal: Simulated Service
def call_service():
    raise TimeoutError("Temporary timeout")

# Retry Helper
def retry_service():
    for attempt in range(3):
        try:
            result = call_service()

            return {
                "ok": True,
                "tool": "retry",
                "result": result,
                "error": None
            }

        except TimeoutError as error:
            print(f"Attempt {attempt + 1} failed:", error)

    return {
        "ok": False,
        "tool": "retry",
        "result": None,
        "error": "All retry attempts failed"
    }

# Main Runner
def main():
    try:
        tool = input(
            "Choose tool (calculator/file_reader/retry): "
        ).lower()

        if tool == "calculator":
            result = calculator_tool()

        elif tool == "file_reader":
            result = file_reader_tool()

        elif tool == "retry":
            result = retry_service()

        else:
            raise ToolExecutionError("Unknown tool selected")

    except ToolExecutionError as error:
        result = {
            "ok": False,
            "tool": tool,
            "result": None,
            "error": str(error)
        }

    print("\nTool Response:")
    print(result)

# Final Top-Level Exception Handler
if __name__ == "__main__":
    try:
        main()

    except Exception as error:
        print({
            "ok": False,
            "tool": "runner",
            "result": None,
            "error": str(error)
        })

    finally:
        print("\nApplication execution finished")