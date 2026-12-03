# Day 12 - Python Classes & Objects

# Mini Project - Simple Agent Object Model

from dataclasses import dataclass

# ModelConfig Class
@dataclass
class ModelConfig:
    model_name: str
    temperature: float = 0.7

# Tool Class
class Tool:
    def __init__(self, name, description):
        self.name = name
        self.description = description

    def run(self, query):
        return f"{self.name} result for: {query}"

# Agent Class
class Agent:
    def __init__(self, name, config, tools):
        self.name = name
        self.config = config
        self.tools = tools
        self.status = "idle"

    # Start Agent
    def start(self):
        self.status = "running"
        return self.show_status()

    # Stop Agent
    def stop(self):
        self.status = "stopped"
        return self.show_status()

    # List Tools
    def show_tools(self):
        return [tool.name for tool in self.tools]

    # Invoke Tool
    def use_tool(self, tool_name, query):
        for tool in self.tools:
            if tool.name == tool_name:
                return {
                    "agent": self.name,
                    "tool": tool.name,
                    "result": tool.run(query)
                }

        return {
            "agent": self.name,
            "error": f"Tool '{tool_name}' not found"
        }

    # Structured Status
    def show_status(self):
        return {
            "agent": self.name,
            "status": self.status,
            "model": self.config.model_name,
            "tools": self.show_tools()
        }

# Create Model Configuration
config = ModelConfig("llama3", 0.7)

# Create Tools
search_tool = Tool("search", "Search information")
calc_tool = Tool("calculator", "Perform calculations")

# Create Agent
agent = Agent("Research Agent", config, [search_tool, calc_tool])

# Start Agent
print("Start Agent:")
print(agent.start())

print()

# List Tools
print("Available Tools:")
print(agent.show_tools())

print()

# Use Search Tool
print("Search Result:")
print(agent.use_tool("search", "What is Agentic AI?"))

print()

# Use Calculator Tool
print("Calculator Result:")
print(agent.use_tool("calculator", "10 + 20"))

print()

# Stop Agent
print("Stop Agent:")
print(agent.stop())