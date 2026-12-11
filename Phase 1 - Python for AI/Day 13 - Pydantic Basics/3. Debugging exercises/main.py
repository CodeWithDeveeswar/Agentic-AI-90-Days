# Day 13 - Pydantic Basics

# pip install pydantic

# -----------------------------------------------------------------------------

# Debugging exercises

# Debug 1: Why does this fail?

# class User:
#     name: str
#     age: int

# user = User(name="A", age=20)

# Ans:
# -> A plain Python class does not provide Pydantic model behavior. 
# -> Inherit from BaseModel to enable Pydantic validation.

from pydantic import BaseModel

class User(BaseModel):
    name: str
    age: int

user = User(name="A", age=20)

print(user)

print() # ---------------------------------------------------------------------

# Debug 2: Why might this accept a string?

# class Count(BaseModel):
#     value: int

# Count(value="10")

# Ans:
# -> Because Pydantic performs type coercion by default. 
# -> Use strict mode if you require an actual integer input.

from pydantic import BaseModel, ConfigDict

class Count(BaseModel):
    model_config = ConfigDict(strict=True)
    value: int

# count = Count(value="10") # validation error
count = Count(value=10)

print(count)

print() # ---------------------------------------------------------------------

# Debug 3: Why is this v1-style code not ideal for our course?

# data = model.dict()

# Ans: 
# -> model.dict() is the Pydantic v1-style method. 
# -> Pydantic v2, use model_dump() to convert a model into a Python dictionary.

from pydantic import BaseModel

class User(BaseModel):
    name: str
    age: int

user = User(name="Deveeswar", age=24)

data = user.model_dump()

print(data)
print(type(data))