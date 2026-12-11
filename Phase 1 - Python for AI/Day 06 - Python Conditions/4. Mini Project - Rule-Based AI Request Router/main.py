# Day 6 - Python Conditions

# Mini Project - Rule-Based AI Request Router

# Build a small CLI program that reads one user question and prints the tool that should handle it.

question = input("Ask your question: ").strip().lower()

if not question:
    route = "Invalid Input"

elif "calculate" in question or "math" in question:
    route = "Calculator Tool"

elif "weather" in question or "rain" in question:
    route = "Weather Tool"

elif "pdf" in question or "document" in question:
    route = "RAG Tool"

elif "code" in question or "python" in question or "program" in question:
    route = "Coding Tool"

else:
    route = "General LLM"

print(f"Selected route: {route}")