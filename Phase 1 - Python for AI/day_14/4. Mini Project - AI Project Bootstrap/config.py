# Day 14 - pip, Virtual Environment, .env & Environment Variables

# Mini Project - AI Project Bootstrap

import os
from dotenv import load_dotenv
from pydantic import BaseModel, Field

load_dotenv()

class Settings(BaseModel):
    model_name: str
    temperature: float = Field(ge=0, le=2)
    max_tokens: int = Field(gt=0)
    api_key: str

def load_settings():
    api_key = os.getenv("API_KEY")

    if not api_key:
        raise RuntimeError("API_KEY is required")

    return Settings(
        model_name=os.getenv("MODEL_NAME", "llama3"),
        temperature=float(os.getenv("TEMPERATURE", "0.7")),
        max_tokens=int(os.getenv("MAX_TOKENS", "500")),
        api_key=api_key
    )