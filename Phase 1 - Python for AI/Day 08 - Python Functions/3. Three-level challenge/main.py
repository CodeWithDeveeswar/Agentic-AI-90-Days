# Day 8 - Python Functions

# Three-level challenge

# Level 1 - Easy

# Create `introduce(name, topic)` and return a personalized learning message.

def introduce(name, topic):
    return f"Hi {name}, you are learning {topic}"
    
print(introduce("Deveeswar", "RAG"))

print() # -----------------------------------------------------------------------------------------------------------------

# Level 2 - Modify

# Create `calculator(a, b, operation="add")`. Support add and multiply. 
# Return "Unsupported operation" for anything else.

def calculator(a, b, operation="add"):
    if operation == "add":
        return a + b

    elif operation == "multiply":
        return a * b
    
    else:
        return "Unsupported operation"

print(calculator(10, 20))
print(calculator(10, 20, "multiply"))
print(calculator(10, 20, "divide"))

print() # -----------------------------------------------------------------------------------------------------------------

# Level 3 - Agent-style Challenge

# Create `choose_tool(task)` that examines a task and returns Calculator Tool, Search Tool, Weather Tool, or No Tool Found. 
# Then test it with at least four different inputs.

def choose_tool(task):
    task = task.lower()

    if "calculate" in task:
        return "Calculator Tool"

    elif "search" in task:
        return "Search Tool"

    elif "weather" in task:
        return "Weather Tool"

    else:
        return "No Tool Found"

print(choose_tool("Calculate 100 + 200"))
print(choose_tool("Search for Python tutorials"))
print(choose_tool("What is the weather today?"))
print(choose_tool("Tell me a joke"))