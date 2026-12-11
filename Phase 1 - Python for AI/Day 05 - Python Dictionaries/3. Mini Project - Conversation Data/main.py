# Day 5 - Python Dictionaries

# Mini Project - Conversation Data

# Build a tiny conversation structure that looks similar to the data you will later pass to an LLM.

messages = [
 {"role": "system", "content": "You are a helpful AI tutor."},
 {"role": "user", "content": "What is Agentic AI?"},
 {"role": "assistant", "content": "Agentic AI can reason and take actions using tools."}
]

for message in messages:
    print(message["role"], ":", message["content"])