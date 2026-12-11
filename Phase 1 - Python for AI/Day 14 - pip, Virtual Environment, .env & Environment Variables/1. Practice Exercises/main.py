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

# -------------------------------------------------------------------------------------

# Exercise 2 - Install pydantic and python-dotenv only inside the virtual environment.

# Install pydantic and python-dotenv inside the virtual environment
# python -m pip install pydantic python-dotenv

# -------------------------------------------------------------------------------------

# Exercise 3 - Run pip list and identify both packages.

# Run pip list to display installed packages
# python -m pip list

# Identify pydantic and python-dotenv in the package list

# Package           Version
# ----------------- -------
# pydantic          2.14.4
# pydantic_core     2.50.5
# python-dotenv     1.2.4

# -------------------------------------------------------------------------------------

# Exercise 4 - Generate requirements.txt using pip freeze.

# Generate requirements.txt with installed package versions
# python -m pip freeze > requirements.txt

# -------------------------------------------------------------------------------------

# Exercise 5 - Deactivate the environment and then reactivate it.

# Deactivate the virtual environment
# deactivate

# Reactivate on Windows PowerShell
# .venv\Scripts\Activate.ps1

# Reactivate on Windows CMD
# .venv\Scripts\activate.bat

# Reactivate on macOS/Linux
# source .venv/bin/activate

# -------------------------------------------------------------------------------------

# Exercise 6 - Create a .env file with MODEL_NAME and TEMPERATURE.

# MODEL_NAME=llama3
# TEMPERATURE=0.7

# -------------------------------------------------------------------------------------

# Exercise 7 - Load those values using load_dotenv() and os.getenv().

import os
from dotenv import load_dotenv

load_dotenv()

model_name = os.getenv("MODEL_NAME")
temperature = os.getenv("TEMPERATURE")

print("Model Name:", model_name)
print("Temperature:", temperature)

print() # -----------------------------------------------------------------------------

# Exercise 8 - Convert TEMPERATURE from string to float.

import os
from dotenv import load_dotenv

load_dotenv()

model_name = os.getenv("MODEL_NAME")
temperature = float(os.getenv("TEMPERATURE", "0.7"))

print("Model Name:", model_name)
print("Temperature:", temperature)
print("Temperature Type:", type(temperature))

print() # -----------------------------------------------------------------------------

# Exercise 9 - Create a .gitignore that ignores .env, .venv, and __pycache__.

# .venv/
# .env
# __pycache__/

# -------------------------------------------------------------------------------------

# Exercise 10 - Create .env.example without any real secret.

# API_KEY=your_api_key_here
# MODEL_NAME=llama3
# TEMPERATURE=0.7

# -------------------------------------------------------------------------------------

# Exercise 11 - Raise a clear error if API_KEY is missing.

import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("API_KEY")

if not api_key:
    raise RuntimeError("API_KEY is missing")

print("API_KEY is available")

print() # -----------------------------------------------------------------------------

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

# -------------------------------------------------------------------------------------

# Quick Quiz

""" 
    1. What does pip primarily do?

        Ans: B) Install Python packages

    2. Why use a virtual environment?

        Ans: B) Isolate project dependencies

    3. Which command creates a venv?

        Ans: B) python -m venv .venv

    4. What does pip freeze > requirements.txt do?

        Ans: B) Saves installed package versions

    5. What does os.getenv("KEY") return when KEY is missing and no default is given?

        Ans: C) None

    6. Should .env with real API keys be committed?

        Ans: B) No

    7. What is .env.example for?

        Ans: B) Show required variable names without secrets

    8. Why prefer python -m pip?

        Ans: A) It clearly uses pip associated with that Python interpreter
        
    9. What should you do after accidentally publishing a real API key?

        Ans: B) Rotate/revoke it
        
    10. Which pattern is strongest?

        Ans: B) .env -> environment -> validation -> app
"""