# Day 14 - pip, Virtual Environment, .env & Environment Variables

# Three-Level Challenge

# Level 1 - Easy

# Create a virtual environment, activate it, install python-dotenv, 
# and read MODEL_NAME from a .env file.

import os
from dotenv import load_dotenv

load_dotenv()

model_name = os.getenv("MODEL_NAME")

print("Model Name:", model_name)

print() # -------------------------------------------------------------

# Level 2 - Modify

# Add TEMPERATURE and MAX_TOKENS, convert them to float/int, 
# and return them from a function called load_config().

import os
from dotenv import load_dotenv
from pydantic import BaseModel, Field

load_dotenv()

class AIConfig(BaseModel):
    model_name: str
    temperature: float
    max_tokens: int = Field(gt=0)

def load_config():
    config = AIConfig(
        model_name=os.getenv("MODEL_NAME"),
        temperature=float(os.getenv("TEMPERATURE")),
        max_tokens=int(os.getenv("MAX_TOKENS"))
    )

    return config

config = load_config()

print(config)

print() # -------------------------------------------------------------

# Level 3 - Agentic AI Challenge

# Create an AIConfig Pydantic model. 
# Load values from .env, validate them, reject missing API keys, 
# and produce a safe config dictionary that does not expose the secret.

import os
from dotenv import load_dotenv
from pydantic import BaseModel, Field

load_dotenv()

class AIConfig(BaseModel):
    model_name: str
    temperature: float = Field(ge=0, le=2)
    max_tokens: int = Field(gt=0)
    api_key: str

def load_config():
    api_key = os.getenv("API_KEY")

    if not api_key:
        raise RuntimeError("API_KEY is required")

    config = AIConfig(
        model_name=os.getenv("MODEL_NAME"),
        temperature=float(os.getenv("TEMPERATURE")),
        max_tokens=int(os.getenv("MAX_TOKENS")),
        api_key=api_key
    )

    safe_config = {
        "model_name": config.model_name,
        "temperature": config.temperature,
        "max_tokens": config.max_tokens
    }

    return safe_config

config = load_config()

print(config)