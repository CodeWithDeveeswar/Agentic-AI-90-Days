# Day 3 - Python Strings

# Three-Level Challenge

# Level 1 - Easy

# Create name, topic, and day. 
# Use an f-string to print: Hi <name>, this is Day 3 and you are learning <topic>.

name = "Devesh"
topic = "Python Strings"
day = "Day 3"

message = f"Hi {name}, this is {day} and you are learning {topic}."
print(message)

print() # -------------------------------------------------------------------------------------------

# Level 2 - Modify

# Take question = " WHAT IS AN AI AGENT? ". 
# Remove spaces, convert to lowercase, replace ai agent with agentic ai, then print the final string.

question = " WHAT IS AN AI AGENT? "
question = question.strip().lower().replace("ai agent", "agentic ai")
print(question)

print() # -------------------------------------------------------------------------------------------

# Level 3 - AI Prompt Builder

# Create variables topic, audience, and style. Build a prompt using an f-string. 
# Example output: Explain RAG to a beginner using a simple real-world example.

topic = "RAG"
audience = "beginner"
style = "simple real-world example"

prompt = f"Explain {topic} to a {audience} using a {style}."
print(prompt)