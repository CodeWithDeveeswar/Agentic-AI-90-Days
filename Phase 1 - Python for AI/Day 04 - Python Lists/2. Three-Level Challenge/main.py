# Day 4 - Python Lists

# Three-Level Challenge

# Level 1 - Easy

# Create a list named tools with calculator, search, and pdf_search. 
# Print the first and last tool.

tools = ["calculator", "search", "pdf_search"]

print("Tools:", tools)

print("\nFirst tool:", tools[0])
print("Last tool:", tools[-1])

print() # ----------------------------------------------------------------------------

# Level 2 - Modify

# Add weather, remove calculator, and print the number of tools remaining.

tools.append("weather")
tools.remove("calculator")

print("Updated tools:", tools)
print("Number of tools remaining:", len(tools))

print() # ----------------------------------------------------------------------------

# Level 3 - Challenge

# Start with messages = []. Use append() to add 3 questions. 
# Loop through them and print Question 1:, Question 2:, Question 3: using enumerate().

messages = []

messages.append("What is Python?")
messages.append("What is an LLM?")
messages.append("What is Agentic AI?")

for i, message in enumerate(messages, start=1):
    print(f"Question {i}: {message}")