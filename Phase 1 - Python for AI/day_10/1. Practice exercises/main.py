# Day 10 - Python Modules & Imports

# Practice exercises

# Exercise 1 - Import math and print the square root of 144.

import math

print(math.sqrt(144))

print() # ------------------------------------------------------------------------------------------------------------------------

# Exercise 2 - Import only choice from random and select one item from a list.

from random import choice

tools = ['search', 'calculator', 'weather']

selected_tool = choice(tools)
print(selected_tool)

print() # ------------------------------------------------------------------------------------------------------------------------

# Exercise 3 - Import datetime and print the current date/time.

from datetime import datetime

now = datetime.now()

print(now)

print() # ------------------------------------------------------------------------------------------------------------------------

# Exercise 4 - Create calculator.py with add() and multiply(); call them from main.py.

from calculator import add, multiply

print(add(10, 5))
print(multiply(10, 5))

print() # ------------------------------------------------------------------------------------------------------------------------

# Exercise 5 - Create messages.py with a function that returns a formatted user message; import it.

from messages import user_message

print(user_message("Devesh", "Welcome to Agentic AI"))

print() # ------------------------------------------------------------------------------------------------------------------------

# Exercise 6 - Import a module using an alias and call one of its functions.

import calculator as calc

print(calc.add(4, 2))

print() # ------------------------------------------------------------------------------------------------------------------------

# Exercise 7 - Add an if __name__ == "__main__": block to a module and observe the difference between direct execution and import.

import calculator as calc

print("Main file executed")
print(calc.add(20, 10))

print() # ------------------------------------------------------------------------------------------------------------------------

# Exercise 8 - Create a tools package containing calculator.py and search.py.

from tools.calculator import calculate
from tools.search import search

print(calculate(10, 5, "add"))
print(calculate(40, 15, "sub"))
print(calculate(20, 2, "multiply"))
print(search("What is RAG?"))

print() # ------------------------------------------------------------------------------------------------------------------------

# Exercise 9 - Intentionally import a missing module, observe the error, then fix the project structure.

# If the module is missing, Python raises ModuleNotFoundError.
# If the module exists, the import succeeds and the code runs.

import mymodule 

print(mymodule.greet())

print() # ------------------------------------------------------------------------------------------------------------------------

# Exercise 10 - Use dir(math) and identify three functions you have not used before.

import math

print(dir(math))
print(math.factorial(5))
print(math.gcd(24, 36))
print(math.isqrt(25))

# --------------------------------------------------------------------------------------------------------------------------------

# Quick Quiz

""" 
    1. What is a Python module?

        Ans: B) A Python file containing reusable code

    2. Which is valid?

        Ans: B) import math

    3. What does from math import sqrt do?

        Ans: B) Imports only sqrt from math

    4. Why use if __name__ == "__main__":?

        Ans: B) To run selected code only when the file is executed directly

    5. What is a package?

        Ans: A) A directory organizing related modules

    6. What can cause circular import problems?

        Ans: A) Two modules importing each other

    7. Which style makes module origin explicit?

        Ans: A) import calculator; calculator.add(...)
"""