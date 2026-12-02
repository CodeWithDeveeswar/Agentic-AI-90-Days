# Day 10 - Python Modules & Imports

# Debugging Exercises

# Debug 1

# import math.py
# print(math.sqrt(16))

# Find and fix the problem.

# Fix: Import math without the .py extension.
# The math module provides the sqrt() function.

import math
print(math.sqrt(16))

print() # ----------------------------------------------------------------------------

# Debug 2

from calculator import multiply
print(multiply(2, 3))

# Why does the import fail?

# Error: ImportError occurs because multiply() is not defined in calculator.py.
# Fix: Define the multiply() function inside calculator.py and import it into main.py.

print() # ----------------------------------------------------------------------------

# Debug 3

import random
print(random.choice([1, 2, 3]))

# Why can this file name create a conflict?

# Error: Naming the file random.py conflicts with Python's built-in random module.
# Fix: Rename random.py to random_demo.py to avoid the naming conflict.