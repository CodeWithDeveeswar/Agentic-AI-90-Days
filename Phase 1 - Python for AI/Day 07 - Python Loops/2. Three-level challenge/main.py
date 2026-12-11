# Day 7 - Python Loops

# Three-level challenge

# Level 1 - Easy

# Create a list of four tools and print each tool using a for loop.

tools = ["calculator", "search", "weather", "pdf_search"]

for tool in tools:
    print(tool)

print() # -----------------------------------------------------------------------------------

# Level 2 - Modify

# Print the same tools with numbering using enumerate().

tools = ["calculator", "search", "weather", "pdf_search"]

for index, tool in enumerate(tools, start=1):
    print(f"Tool {index}: {tool}")

print() # -----------------------------------------------------------------------------------

# Level 3 - Challenge

# Build a tiny tool finder. Given a requested tool name, loop through the available tools. 
# If found, print "Tool Found" and stop. If not found after the loop, print "Tool Not Found".

tools = ["calculator", "search", "weather", "pdf_search"]
requested_tool = "search"

for tool in tools:
    if tool == requested_tool:
        print("Tool Found")
        break
else: 
    print("Tool Not Found")