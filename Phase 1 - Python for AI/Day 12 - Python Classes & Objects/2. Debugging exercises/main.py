# Day 12 - Python Classes & Objects

# Debugging exercise 1

# class Agent:
#     def __init__(name):
#         self.name = name

# Find and fix every problem.

class Agent:
    def __init__(self, name):
        self.name = name

agent = Agent("Research Agent")

print(agent.name)

print() # ------------------------------------------------------------------------------

# Debugging exercise 2

# class Agent:
#     tools = []

#     def add_tool(self, tool):
#         self.tools.append(tool)

# a = Agent()
# b = Agent()
# a.add_tool("search")
# print(b.tools)

# Why does b also see "search"? Rewrite the class so each object has its own tools list.

# Ans: Because tools = [] is a class variable. All objects share the same list.

class Agent:
    def __init__(self):
        self.tools = []

    def add_tool(self, tool):
        self.tools.append(tool)

a = Agent()
b = Agent()

a.add_tool("search")

print("Agent A:", a.tools)
print("Agent B:", b.tools)