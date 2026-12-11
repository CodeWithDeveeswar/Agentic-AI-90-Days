# Day 14 - pip, Virtual Environment, .env & Environment Variables

# Mini Project - AI Project Bootstrap

# Create an AIConfig Pydantic model. 
# Load values from .env, validate them, reject missing API keys, 
# and produce a safe config dictionary that does not expose the secret.

# main.py should print only non-secret configuration values.
# config.py should load environment variables and return validated configuration.

from config import load_settings

config = load_settings()

safe_config = {
    "model_name": config.model_name,
    "temperature": config.temperature,
    "max_tokens": config.max_tokens
}

print(safe_config)