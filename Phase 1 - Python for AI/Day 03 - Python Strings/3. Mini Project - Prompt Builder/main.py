# Day 3 - Python Strings

# Mini Project - Prompt Builder

# Build a small Python program that collects three values and creates an AI prompt.

topic = input("Enter a topic: ")
audience = input("Who is the audience? ")
style = input("Explanation style: ")

prompt = f"Explain {topic} to {audience} in a {style} way."

print("\nGenerated Prompt:")
print(prompt)