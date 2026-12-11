# Day 2 - Python Variables & Data Types

# Three-Level Challenge

# Level 1 - Easy

# Create four variables: student_name, learning_topic, day, completed. 
# Print the values and their datatypes.

student_name = "DEVEESWAR K"
learning_topic = "Agentic AI"
day = 2
completed = True

print(student_name, type(student_name))
print(learning_topic, type(learning_topic))
print(day, type(day))
print(completed, type(completed))

print() # ----------------------------------------------------------------------------------------

# Level 2 - Modify

# Create your own AI model configuration using model_name, temperature, max_tokens, and is_active. 
# Change the values and run the program again.

model_name = ""
temperature = 0
max_tokens = 0
is_active = False

model_name = "GPT"
temperature = 0.5
max_tokens = 4096
is_active = True

print("Model Name:", model_name)
print("Temperature:", temperature)
print("Max Tokens:", max_tokens)
print("Is Active:", is_active)

print() # ----------------------------------------------------------------------------------------

# Level 3 - Challenge

# Ask the user for their name and age using input(). 
# Convert age to an integer. 
# Print a message showing their name, their current age, and their age next year.

name = input("Enter your name: ")
age = int(input("Enter your age: "))

print("Hello,", name, "! You are", age, "years old.")
print("Next year, you will be", age + 1, "years old.")
