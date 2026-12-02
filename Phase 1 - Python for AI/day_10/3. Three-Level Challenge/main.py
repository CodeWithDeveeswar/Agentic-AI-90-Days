# Day 10 - Python Modules & Imports

# Three-Level Challenge

# Level 1 - Easy

# Create greetings.py with hello(name). Import it in main.py.

from greetings import hello

print(hello("Devesh"))

print() # -----------------------------------------------------------------------------

# Level 2 - Modify

# Create calculator.py with add, subtract, multiply, and divide functions. 
# Import only the functions you need.

from calculator import add, multiply

print(add(10, 5))
print(multiply(10, 5))

print() # -----------------------------------------------------------------------------

# Level 3 - Agentic AI Challenge: 

# Create a tools package with calculator.py, search.py, and weather.py. 
# Each file must expose one function. 
# Import all three into main.py and call the correct one based on a tool_name variable.

from tools.calculator import calculator
from tools.search import search
from tools.weather import weather

tool_name = "weather"

if tool_name == "calculator":
    print(calculator(10, 5))

elif tool_name == "search":
    print(search("Agentic AI"))

elif tool_name == "weather":
    print(weather("Chennai"))

else:
    print("Unknown tool")