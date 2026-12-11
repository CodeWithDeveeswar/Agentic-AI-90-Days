# Day 14 - pip, Virtual Environment, .env & Environment Variables

# Debugging Exercises

# Debug 1: Why might this return None?

# import os
# print(os.getenv("MODEL_NAME"))

# Ans:
# -> os.getenv() returns None if the environment variable is not found. 
# -> Use load_dotenv() to load variables from the .env file.

import os
from dotenv import load_dotenv

load_dotenv()

print(os.getenv("MODEL_NAME"))

print() # ----------------------------------------------------------------------------------

# Debug 2: Why might this still use the wrong Python?

# pip install pydantic
# python app.py

# Ans: 
# -> pip install might install the package into a different Python environment. 
# -> Use python -m pip install pydantic to install it using the selected Python interpreter.

# python -m pip install pydantic
# python app.py

# ------------------------------------------------------------------------------------------

# Debug 3: What is dangerous here?

# API_KEY = "real-secret"
# print(API_KEY)

# Ans:
# -> Hardcoding and printing a real API key can expose sensitive information. 
# -> Store it in .env and access it using os.getenv("API_KEY").

import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("API_KEY")

if not api_key:
    raise RuntimeError("API_KEY is missing")

print("API_KEY is available")