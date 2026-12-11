# Day 12 - Python Classes & Objects

# Practice Exercises

# Exercise 1 - Create a Student class with name and course attributes and a display() method.

class Student:
    def __init__(self, name, course):
        self.name = name
        self.course = course

    def display(self):
        return f"Hi {self.name}, you are learning {self.course}"
    
student = Student("Devesh", "Agentic AI")

print(student.display())

print() # -------------------------------------------------------------------------------------------

# Exercise 2 - Create a Calculator class with add(), subtract(), multiply(), and divide() methods.

class Calculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):    
        if b == 0:
            return "Error: Cannot divide by zero"
        
        return a / b

calc = Calculator()

print(calc.add(10, 5))
print(calc.subtract(10, 5))
print(calc.multiply(10, 5))
print(calc.divide(10, 0))

print() # -------------------------------------------------------------------------------------------

# Exercise 3 - Create two Agent objects with different names and statuses. Print each object state.

class Agent:
    def __init__(self, name, status):
        self.name = name
        self.status = status

    def show_status(self):
        return {
            "name": self.name, 
            "status": self.status
        }

agent1 = Agent("Research Agent", "running")
agent2 = Agent("Writer Agent", "idle")

print(agent1.show_status())
print(agent2.show_status())

print() # -------------------------------------------------------------------------------------------

# Exercise 4 - Create an AIModel class with name, temperature, and max_tokens attributes.

class AIModel:
    def __init__(self, name, temperature, max_tokens):
        self.name = name
        self.temperature = temperature
        self.max_tokens = max_tokens

    def show_config(self):
        return {
            "name": self.name,
            "temperature": self.temperature,
            "max_tokens": self.max_tokens
        }

model = AIModel("llama3", 0.7, 2000)

print(model.show_config())

print() # -------------------------------------------------------------------------------------------

# Exercise 5 - Add a set_temperature() method that validates 0 <= temperature <= 2.

class AIModel:
    def __init__(self, name, temperature):
        self.name = name
        self.temperature = temperature

    def set_temperature(self, temperature):
        if 0 <= temperature <= 2:
            self.temperature = temperature
            return "Temperature updated successfully"
        
        else:
            return "Invalid temperature"

model = AIModel("llama3", 0.7)

print(model.set_temperature(1.5))
print(model.temperature)

print(model.set_temperature(3))
print(model.temperature)

print() # -------------------------------------------------------------------------------------------

# Exercise 6 - Create a Tool class with name and description. Add a run() method returning a message.

class Tool:
    def __init__(self, name, description):
        self.name = name
        self.description = description

    def run(self):
        return f"{self.name} is running: {self.description}"

tool = Tool("Search Tool", "Search information")

print(tool.run())

print() # -------------------------------------------------------------------------------------------

# Exercise 7 - Create an Agent class that stores a list of Tool objects.

class Tool:
    def __init__(self, name, description):
        self.name = name
        self.description = description

    def run(self):
        return f"{self.name} is running"


class Agent:
    def __init__(self, name, tools):
        self.name = name
        self.tools = tools

    def show_tools(self):
        for tool in self.tools:
            print(tool.name, "-", tool.description)


search_tool = Tool("Search Tool", "Search information")
calc_tool = Tool("Calculator Tool", "Perform calculations")

agent = Agent("Research Agent", [search_tool, calc_tool])

print("Agent:", agent.name)
agent.show_tools()

print() # -------------------------------------------------------------------------------------------

# Exercise 8 - Add __str__ to the Agent class so print(agent) is readable.

class Agent:
    def __init__(self, name, status):
        self.name = name
        self.status = status

    def __str__(self):
        return f"Agent(name={self.name}, status={self.status})"

agent = Agent("Research", "running")

print(agent)

print() # -------------------------------------------------------------------------------------------

# Exercise 9 - Create BaseAgent and ResearchAgent using inheritance.

class BaseAgent:
    def __init__(self, name):
        self.name = name
        
    def run(self):
        return f"{self.name} is running"
    
class ResearchAgent(BaseAgent):
    def search(self, query):
        return f"Searching for: {query}"
    
agent = ResearchAgent("Research Agent")

print(agent.run())
print(agent.search("Agentic AI"))

print() # -------------------------------------------------------------------------------------------

# Exercise 10 - Create a ModelConfig dataclass with model_name and temperature fields.

from dataclasses import dataclass

@dataclass
class ModelConfig:
    model_name: str
    temperature: float = 0.7

config = ModelConfig("llama3")

print(config)

# ---------------------------------------------------------------------------------------------------

# Quick Quiz

""" 
    1. What is a class?

        Ans: A blueprint used to create objects.

    2. What is an object?

        Ans: An instance created from a class.

    3. What does self refer to?

        Ans: The current object instance.

    4. When is __init__ commonly called?

        Ans: Automatically when an object is initialized after creation.

    5. Instance variable or class variable: self.name?

        Ans: Instance variable.

    6. Which decorator creates a class method?

        Ans: @classmethod

    7. Which method gives a human-friendly print representation?

        Ans: __str__

    8. What does inheritance allow?

        Ans: Reuse and extension of parent-class behavior.
        
    9. What is composition?

        Ans: Building one object using other objects.
        
    10. Why is tools = [] as a class variable risky?

        Ans: All instances may share the same mutable list.
"""