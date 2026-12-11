# Day 12 - Python Classes & Objects

# Three-level challenge

# Level 1 - Easy

# Create an Agent class with name and status. Add start(), stop(), and show_status().

class Agent:
    def __init__(self, name):
        self.name = name
        self.status = "idle"

    def start(self):
        self.status = "running"

    def stop(self):
        self.status = "stopped"

    def show_status(self):
        return f"{self.name}: {self.status}"

agent = Agent("Research Agent")

agent.start()
print(agent.show_status())

agent.stop()
print(agent.show_status())

print() # ---------------------------------------------------------------------------------------- 

# Level 2 - Modify

# Add a tools list, add_tool(tool), remove_tool(tool), and a method that returns all tools.

class Agent:
    def __init__(self, name):
        self.name = name
        self.tools = []

    def add_tool(self, tool):
        self.tools.append(tool)

    def remove_tool(self, tool):
        if tool in self.tools:
            self.tools.remove(tool)
            return f"{tool} removed successfully"
        
        return f"{tool} not found"

    def get_tools(self):
        return self.tools

agent = Agent("Research Agent")

agent.add_tool("search")
agent.add_tool("calculator")
agent.add_tool("pdf_search")

print("Tools:", agent.get_tools())
print(agent.remove_tool("calculator"))
print("Updated Tools:", agent.get_tools())

print() # ---------------------------------------------------------------------------------------- 

# Level 3 - Builder

# Create separate Tool and Agent classes. Store Tool objects inside the Agent. 
# Add a use_tool(tool_name, query) method that finds the matching tool and calls its run() method.
# Return a useful error if no tool matches.

class Tool:
    def __init__(self, name, description):
        self.name = name
        self.description = description

    def run(self, query):
        return f"{self.name} result for: {query}"

class Agent:
    def __init__(self, name, tools):
        self.name = name
        self.tools = tools

    def use_tool(self, tool_name, query):
        for tool in self.tools:
            if tool.name == tool_name:
                return tool.run(query)

        return f"Error: Tool '{tool_name}' not found"

search_tool = Tool("search", "Search information")
calc_tool = Tool("calculator", "Perform calculations")

agent = Agent("Research Agent", [search_tool, calc_tool])

print(agent.use_tool("search", "What is RAG?"))
print(agent.use_tool("calculator", "10 + 20"))
print(agent.use_tool("pdf_search", "Search Python classes and objects"))