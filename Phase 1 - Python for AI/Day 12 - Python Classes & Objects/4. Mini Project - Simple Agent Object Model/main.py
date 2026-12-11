# Day 12 - Python Classes & Objects

# Mini Project - Simple Agent Object Model

# Build a mini project using three classes: ModelConfig, Tool, and Agent.
# ModelConfig stores model name and temperature.
# Tool stores name and a callable function or simple behavior.
# Agent stores name, config, tool list, and status.
# Agent can start and stop.
# Agent can list available tools.
# Agent can invoke a tool by name.
# Agent returns structured dictionaries for status and tool results.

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

    def start(self):
        self.status = "running"

    def stop(self):
        self.status = "stopped"

    def list_tools(self):
        return [tool.name for tool in self.tools]

    def show_status(self):
        return {
            "agent": self.name,
            "status": self.status,
            "model": self.config.model_name,
            "tools": self.list_tools()
        }

    def use_tool(self, tool_name, query):
        for tool in self.tools:
            if tool.name == tool_name:
                return {
                    "ok": True,
                    "tool": tool.name,
                    "result": tool.run(query),
                    "error": None
                }

        return {
            "ok": False,
            "tool": tool_name,
            "result": None,
            "error": f"Tool '{tool_name}' not found"
        }

# Create ModelConfig Object
config = ModelConfig("llama3", 0.7)

# Create Tool Objects
search_tool = Tool("search", "Search information")
calc_tool = Tool("calculator", "Perform calculations")

# Create Agent Object
agent = Agent(
    "Research Agent",
    config,
    [search_tool, calc_tool]
)

# Start Agent
agent.start()

# Display Agent Status
print("Agent Status:")
print(agent.show_status())

print()

# List Tools
print("Available Tools:")
print(agent.list_tools())

print()

# Use Search Tool
print("Search Tool:")
print(agent.use_tool("search", "What is RAG?"))

print()

# Use Calculator Tool
print("Calculator Tool:")
print(agent.use_tool("calculator", "10 + 20"))

print()

# Use Unsupported Tool
print("Unknown Tool:")
print(agent.use_tool("pdf_search", "Search Python classes"))

print()

# Stop Agent
agent.stop()

# Display Final Agent Status
print("Final Agent Status:")
print(agent.show_status())