# Day 8 - Python Functions

# Practice Exercises

# Exercise 1 - Create a function `say_hello()` that prints "Hello, Agentic AI!".

def say_hello():
    print("Hello, Agentic AI!")

say_hello()

print() # ---------------------------------------------------------------------------------------

# Exercise 2 - Create `greet(name)` that returns `Hello <name>`.

def greet(name):
    return f"Hello {name}"

print(greet("Devesh"))

print() # ---------------------------------------------------------------------------------------

# Exercise 3 - Create `multiply(a, b)` that returns the product.

def multiply(a, b): 
    return a * b

result = multiply(10, 20)
print(result)

print() # ---------------------------------------------------------------------------------------

# Exercise 4 - Create `introduce(name, topic)` that returns a formatted sentence.

def introduce(name, topic):
     return f"Hi {name}, you are learning {topic}"

print(introduce("Devesh", "Agentic AI"))

print() # ---------------------------------------------------------------------------------------

# Exercise 5 - Create `is_even(number)` that returns True if the number is even, otherwise False.

def is_even(number):
    return number % 2 == 0

print(is_even(10))
print(is_even(7))

print() # ---------------------------------------------------------------------------------------

# Exercise 6 - Create `clean_text(text)` that strips spaces and converts text to lowercase.

def clean_text(text):
    return text.strip().lower()

print(clean_text("   HELLO AGENTIC AI   "))

print() # ---------------------------------------------------------------------------------------

# Exercise 7 - Create `model_prompt(topic, tone="simple")` using a default argument.

def model_prompt(topic, tone="simple"):
    return f"Explain {topic} in a {tone} way."

print(model_prompt("RAG"))
print(model_prompt("RAG", "technical"))

print() # ---------------------------------------------------------------------------------------

# Exercise 8 - Create `stats(a, b)` that returns both sum and product, then unpack the results.

def stats(a, b):
    sum = a + b
    product = a * b
    return sum, product

result_sum, result_product = stats(10, 20)

print("Sum:", result_sum)
print("Product:", result_product)

print() # ---------------------------------------------------------------------------------------

# Exercise 9 - Create `show_tools(*tools)` and print each received tool.

def show_tools(*tools):
    for tool in tools:
        print(tool)

show_tools("calculator", "search", "weather", "pdf_search")

print() # ---------------------------------------------------------------------------------------

# Exercise 10 - Create `build_config(**settings)` and return the settings dictionary.

def build_config(**settings):
    return settings

config = build_config(
    model="demo-model",
    temperature=0.7,
    max_tokens=500
)

print(config)

# -----------------------------------------------------------------------------------------------

# Quick Quiz

""" 
    1. Which keyword is used to define a function?

        Ans: B) def

    2. What is `name` in `def greet(name):`?

        Ans: B) parameter

    3. What does `return` do?

        Ans: B) sends a value back

    4. What does a function return if no explicit return is used?

        Ans: C) None

    5. Which syntax accepts flexible keyword arguments?

        Ans: B) **kwargs
"""