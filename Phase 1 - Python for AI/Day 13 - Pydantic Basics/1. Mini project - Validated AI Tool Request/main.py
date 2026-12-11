# Day 13 - Pydantic Basics

# pip install pydantic

# ----------------------------------------------------------------

# Mini project - Validated AI Tool Request

# Build a small tool request model and a router. 
# The router should only run after Pydantic validates the request.

from typing import Literal
from pydantic import BaseModel, Field, ValidationError

class ToolRequest(BaseModel):
    tool: Literal["search", "calculator"]
    query: str = Field(min_length=1)

def run_tool(request: ToolRequest):
    if request.tool == "search":
        return {"tool": "search", "query": request.query}
    
    return {"tool": "calculator", "query": request.query}

raw = {"tool": "search", "query": "What is RAG?"}

try:
    request = ToolRequest.model_validate(raw)
    print(run_tool(request))

except ValidationError as error:
    print(error)