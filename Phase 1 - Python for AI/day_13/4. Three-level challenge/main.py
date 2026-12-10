# Day 13 - Pydantic Basics

# pip install pydantic

# ----------------------------------------------------------------------------

# Three-level challenge

# Level 1 - Easy

# Build an AIModelConfig with model_name, temperature, max_tokens, and active. 
# Print the validated model.

from pydantic import BaseModel

class AIModelConfig(BaseModel):
    model_name: str
    temperature: float
    max_tokens: int
    active: bool

config = AIModelConfig(
    model_name="llama3",
    temperature=0.7,
    max_tokens=500,
    active=True
)

print(config)

print() # --------------------------------------------------------------------

# Level 2 - Modify 

# Add constraints: temperature 0-2 and max_tokens 1-8192. 
# Add a default temperature of 0.7.

from pydantic import BaseModel, Field

class AIModelConfig(BaseModel):
    model_name: str
    temperature: float = Field(default=0.7, ge=0.0, le=2.0)
    max_tokens: int = Field(gt=0, le=8192)
    active: bool

config = AIModelConfig(
    model_name="llama3",
    max_tokens=500,
    active=True
)

print(config)

print() # --------------------------------------------------------------------

# Level 3 - Agentic AI

# Build ToolRequest and ToolResult models, 
# validate raw input, route to a fake tool, and return a validated ToolResult.

from typing import Literal
from pydantic import BaseModel, Field, ValidationError

class ToolRequest(BaseModel):
    tool: Literal["search", "calculator"]
    query: str = Field(min_length=1)

class ToolResult(BaseModel):
    answer: str
    sources: list[str]
    success: bool

def run_tool(request: ToolRequest):
    if request.tool == "search":
        return ToolResult(
            answer="Example answer",
            sources=["doc1"],
            success=True
        )

    return ToolResult(
        answer="Example answer",
        sources=["doc1"],
        success=True
    )

raw = {"tool": "search", "query": "What is RAG?"}

try:
    request = ToolRequest.model_validate(raw)
    result = run_tool(request)
    print(result)

except ValidationError as error:
    print(error)