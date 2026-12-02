# Day 10 - Python Modules & Imports

# Mini Project - Modular AI Tool Runner

from tools.calculator import calculator
from tools.search import search
from tools.weather import weather

tool = "search"

if tool == "calculator":
    print(calculator(10, 5))

elif tool == "search":
    print(search("Agentic AI"))

elif tool == "weather":
    print(weather("Chennai"))

else:
    print("Unknown tool")