# Day 6 - Python Conditions

# Three-Level Challenge

# Level 1 - Easy

# Create temperature = 0.7. If it is greater than 0.5, print "Creative mode"; 
# otherwise print "Focused mode".

temperature = 0.7

if temperature > 0.5:
    print("Creative mode")
else:
    print("Focused mode")

print() # ------------------------------------------------------------------------------------------------------

# Level 2 - Modify

# Create user_role and is_verified. 
# Allow access only when the role is admin OR editor, and the user is verified.

user_role = "editor"
is_verified = True

if (user_role == "admin" or user_role == "editor") and is_verified:
    print("Access Granted")
else:
    print("Access Denied")

print() # ------------------------------------------------------------------------------------------------------

# Level 3 - Agent-Style Challenge

# Build a simple router using user_input. 
# Route math-related text to Calculator, weather-related text to Weather, document/PDF-related text to RAG, 
# and everything else to General LLM.

user_input = input("Ask your question: ").strip().lower()

if "calculate" in user_input or "math" in user_input or "sum" in user_input or "multiply" in user_input:
    print("Routing to Calculator")

elif "weather" in user_input or "temperature" in user_input or "forecast" in user_input or "rain" in user_input:
    print("Routing to Weather")

elif "pdf" in user_input or "document" in user_input or "file" in user_input or "report" in user_input:
    print("Routing to RAG")

else:
    print("Routing to General LLM")