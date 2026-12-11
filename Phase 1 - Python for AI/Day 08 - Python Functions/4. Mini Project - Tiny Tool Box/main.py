# Day 8 - Python Functions

# Mini Project - Tiny Tool Box

# Build three functions and a router. 
# The router should choose which tool function to call based on a simple command.

def calculator(a, b):
    return a + b

def search(query):
    return f"Searching: {query}"

def weather(city):
    return f"Checking weather for: {city}"

def run_tool(tool_name):
    if tool_name == "calculator":
        return calculator(10, 20)
    
    elif tool_name == "search":
        return search("Agentic AI")
    
    elif tool_name == "weather":
        return weather("Chennai")
    
    else:
        return "Unknown tool"

print(run_tool("weather"))