# Day 7 - Python Loops

# Mini project - Message Processor

# Build a program that processes user messages one by one and ignores blank messages.

messages = [
    "What is AI?",
    "",
    "Explain RAG",
    "Explain LangGraph"
]

for message in messages:
    if message == "":
        continue
    print("Processing:", message)