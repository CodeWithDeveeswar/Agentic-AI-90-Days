# Day 5 - Python Dictionaries

# Three-Level Challenge

# Level 1 - Easy

# Create an AI model dictionary and print each value.

model = {
 "name": "llama3",
 "temperature": 0.7,
 "active": True
}

for value in model.values():
    print(value)

print() # --------------------------------------------------------------------------------

# Level 2 - Modify

# Add max_tokens, change temperature to 0.3, and remove active.

model.update({"max_tokens": 500, "temperature": 0.3})
model.pop("active")
print(model)

print() # --------------------------------------------------------------------------------

# Level 3 - Challenge

# Create a list named messages containing three dictionaries: system, user, and assistant. 
# Loop through the list and print each role and content.

messages = [
    {"role": "system", "content": "You are an Agentic AI assistant."},
    {"role": "user", "content": "What is an AI agent?"},
    {"role": "content", "content": "An AI agent plans and acts to achieve goals."}
]

for message in messages:
    print(message["role"], ":", message["content"])