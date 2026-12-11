# Day 13 - Pydantic Basics

# pip install pydantic

# ----------------------------------------------------------------------------------------

# Practice exercises

# Exercise 1 - Create a Student model with name, age, and completed fields.

from pydantic import BaseModel

class Student(BaseModel):
    name: str
    age: int 
    completed: bool

student = Student(
    name="Deveeswar", age=22, completed=True)

print(student)

print() # --------------------------------------------------------------------------------

# Exercise 2 - Create a ModelConfig with model_name, temperature, and max_tokens.

from pydantic import BaseModel

class ModelConfig(BaseModel):
    model_name: str
    temperature: float
    max_tokens: int

config = ModelConfig(
    model_name="llama3",
    temperature=0.7,
    max_tokens=500
)

print(config)

print() # --------------------------------------------------------------------------------

# Exercise 3 - Add a default value of 0.7 for temperature.

from pydantic import BaseModel

class ModelConfig(BaseModel):
    model_name: str
    temperature: float = 0.7
    max_tokens: int

config = ModelConfig(
    model_name="llama3",
    max_tokens=500
)

print(config)

print() # --------------------------------------------------------------------------------

# Exercise 4 - Make description optional.

from pydantic import BaseModel

class ModelConfig(BaseModel):
    model_name: str
    temperature: float = 0.7
    max_tokens: int
    description: str | None = None

config = ModelConfig(
    model_name="llama3",
    max_tokens=500
)

print(config)

print() # --------------------------------------------------------------------------------

# Exercise 5 - Constrain temperature between 0 and 2.

from pydantic import BaseModel, Field

class ModelConfig(BaseModel):
    model_name: str
    temperature: float = Field(default=0.7, ge=0.0, le=2.0)
    max_tokens: int
    description: str | None = None

config = ModelConfig(
    model_name="llama3",
    max_tokens=500
)

print(config)

print() # --------------------------------------------------------------------------------

# Exercise 6 - Create a SearchInput model where top_k must be between 1 and 10.

from pydantic import BaseModel, Field

class SearchInput(BaseModel):
    query: str
    top_k: int = Field(default=3, ge=1, le=10)

search = SearchInput(query="What is RAG?", top_k=5)

print(search)

print() # --------------------------------------------------------------------------------

# Exercise 7 - Create a nested Tool model inside an Agent model.

from pydantic import BaseModel

class Tool(BaseModel):
    name: str
    enabled: bool = True

class Agent(BaseModel):
    name: str
    tool: Tool

agent = Agent(
    name="Research Agent",
    tool={"name": "search", "enabled": True}
)

print(agent)
print(agent.name)
print(agent.tool.name)

print() # --------------------------------------------------------------------------------

# Exercise 8 - Create an AgentState with a list of messages using default_factory.

from pydantic import BaseModel, Field

class AgentState(BaseModel):
    messages: list[str] = Field(default_factory=list)

agent = AgentState()

print(agent)

print() # --------------------------------------------------------------------------------

# Exercise 9 - Convert a model to dict using model_dump().

from pydantic import BaseModel

class Agent(BaseModel):
    name: str
    tools: list[str]

agent = Agent(
    name="Research Agent",
    tools=["search", "calculator"]
)

data = agent.model_dump()

print(data)
print(type(data))

print() # --------------------------------------------------------------------------------

# Exercise 10 - Convert a model to JSON using model_dump_json().

class Agent(BaseModel):
    name: str
    tools: list[str]

agent = Agent(
    name="Research Agent",
    tools=["search", "calculator"]
)

json_text = agent.model_dump_json(indent=2)

print(json_text)

print() # --------------------------------------------------------------------------------

# Exercise 11 - Validate a raw dictionary using model_validate().

from pydantic import BaseModel

class AIModelConfig(BaseModel):
    model_name: str
    temperature: float
    max_tokens: int
    active: bool

raw_data = {
    "model_name": "llama3",
    "temperature": 0.7,
    "max_tokens": 500,
    "active": True
}

config = AIModelConfig.model_validate(raw_data)

print(config)

print() # -------------------------------------------------------------------------------- 

# Exercise 12 - Write a field validator that strips whitespace and rejects an empty query.

from pydantic import BaseModel, field_validator

class SearchInput(BaseModel):
    query: str

    @field_validator("query")
    @classmethod
    def query_must_not_be_empty(cls, value):
        if not value.strip():
            raise ValueError("query cannot be empty")
        
        return value.strip()

search = SearchInput(query="  What is RAG?  ")

print(search)

# ----------------------------------------------------------------------------------------

# Quick Quiz

""" 
    1. What does BaseModel provide?

        Ans: A) Validation and model behavior

    2. Which method returns a Python dictionary in Pydantic v2?

        Ans: B) model_dump()

    3. Which method returns JSON text?

        Ans: A) model_dump_json()

    4. What happens when a field cannot be validated?

        Ans: B) ValidationError

    5. What does Field(ge=0, le=2) express?

        Ans: B) Numeric range

    6. Which is good for tool input?

        Ans: B) A focused Pydantic model

    7. What does extra="forbid" help with?

        Ans: A) Rejecting unknown fields

    8. What is strict mode useful for?

        Ans: B) Prevent type coercion
"""