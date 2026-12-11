# Day 6 - Python Conditions

# Debugging Exercises

# Fix this

# age = 20
# if age = 20:
# print("Age is 20")

age = 20
if age == 20:
    print("Age is 20")

print() # ----------------------------

# Fix this

# score = input("Score: " )

# if score >= 50:
#  print("Pass")

score = int(input("Score: " ))

if score >= 50:
    print("Pass")

print() # ----------------------------

# Think: what is wrong with the logic?

# tool = "search"

# if tool == "search":
#  print("Search")
# if tool == "search":
#  print("Another search branch")

tool = "search"

if tool == "search":
    print("Search")
    print("Another search branch")