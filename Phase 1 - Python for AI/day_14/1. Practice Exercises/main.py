# Day 14 - pip, Virtual Environment, .env & Environment Variables

# Practice Exercises

# Exercise 1 - Create a virtual environment named .venv and activate it.

# Create a virtual environment
# python -m venv .venv

# Activate on Windows PowerShell
# .venv\Scripts\Activate.ps1

# Activate on Windows CMD
# .venv\Scripts\activate.bat

# Activate on macOS/Linux
# source .venv/bin/activate

# Exercise 2 - Install pydantic and python-dotenv only inside the virtual environment.

# Install pydantic and python-dotenv inside the virtual environment
# python -m pip install pydantic python-dotenv

# Exercise 3 - Run pip list and identify both packages.

# Run pip list to display installed packages
# python -m pip list

# Identify pydantic and python-dotenv in the package list

# Exercise 4 - Generate requirements.txt using pip freeze.

# Generate requirements.txt with installed package versions
# python -m pip freeze > requirements.txt

# Exercise 5 - Deactivate the environment and then reactivate it.

# Deactivate the virtual environment
# deactivate

# Reactivate on Windows PowerShell
# .venv\Scripts\Activate.ps1

# Reactivate on Windows CMD
# .venv\Scripts\activate.bat

# Reactivate on macOS/Linux
# source .venv/bin/activate

# Exercise 6 - Create a .env file with MODEL_NAME and TEMPERATURE.

# Exercise 7 - Load those values using load_dotenv() and os.getenv().

import os
from dotenv import load_dotenv

load_dotenv()

model_name = os.getenv("MODEL_NAME")
temperature = os.getenv("TEMPERATURE")

print("Model Name:", model_name)
print("Temperature:", temperature)

print()

# Exercise 8 - Convert TEMPERATURE from string to float.

import os
from dotenv import load_dotenv

load_dotenv()

model_name = os.getenv("MODEL_NAME")
temperature = float(os.getenv("TEMPERATURE", "0.7"))

print("Model Name:", model_name)
print("Temperature:", temperature)
print("Temperature Type:", type(temperature))

print()

# Exercise 9 - Create a .gitignore that ignores .env, .venv, and __pycache__.

# Exercise 10 - Create .env.example without any real secret.

# Exercise 11 - Raise a clear error if API_KEY is missing.

import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("API_KEY")

if not api_key:
    raise RuntimeError("API_KEY is missing")

print("API_KEY is available")

print()

# Exercise 12 - Combine Pydantic with environment variables to validate max_tokens > 0.

import os
from dotenv import load_dotenv
from pydantic import BaseModel, Field

load_dotenv()

class AIConfig(BaseModel):
    model_name: str
    temperature: float
    max_tokens: int = Field(gt=0)

config = AIConfig(
    model_name=os.getenv("MODEL_NAME"),
    temperature=float(os.getenv("TEMPERATURE")),
    max_tokens=int(os.getenv("MAX_TOKENS"))
)

print(config)