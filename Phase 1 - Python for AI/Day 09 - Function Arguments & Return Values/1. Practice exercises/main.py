# Day 9 - Function Arguments & Return Values

# Practice exercises

# Exercise 1 - Create full_name(first, last) and return the combined name.

def full_name(first, last):
    return f'{first} {last}'

print(full_name("Deveeswar", "Kandhan"))

print() # ---------------------------------------------------------------------------------------------------

# Exercise 2 - Create power(number, exponent=2). Call it with and without exponent.

def power(number, exponent=2):
    return number ** exponent

print(power(5))
print(power(5, 3))

print() # ---------------------------------------------------------------------------------------------------

# Exercise 3 - Create model_config(model, temperature=0.7) returning a dictionary.

def model_config(model, temperature=0.7):
    return {'model': model, 'temperature': temperature}

print(model_config('llama3'))
print(model_config('claude-sonnet-4', 0.5))
print(model_config(temperature=0.3, model='gemini-2.5-pro'))
print(model_config('gpt-4', temperature=0.9))

print() # ---------------------------------------------------------------------------------------------------

# Exercise 4 - Create is_adult(age) returning True/False.

def is_adult(age):
    return age >= 18

print(is_adult(22))  
print(is_adult(15))  

print() # ---------------------------------------------------------------------------------------------------

# Exercise 5 - Create min_max(numbers) returning minimum and maximum.

def min_max(numbers):
    minimum = min(numbers)
    maximum = max(numbers)
    return minimum, maximum

result = min_max([10, 5, 25, 3, 15])
print(result)

minimum, maximum = min_max([10, 5, 25, 3, 15])
print("Minimum:", minimum)
print("Maximum:", maximum)

print() # ---------------------------------------------------------------------------------------------------

# Exercise 6 - Create format_message(role, content) returning a dictionary.

def format_message(role, content):
    return {'role': role, 'content': content}

result = format_message("user", "Hello Python")
print(result)

print() # ---------------------------------------------------------------------------------------------------

# Exercise 7 - Create count_items(*items) returning the number of supplied items.

def count_items(*items):
    return len(items)

print(count_items("LLM", "RAG", "Agentic AI"))
print(count_items(10, 20, 30, 40, 50))
print(count_items())    

print() # ---------------------------------------------------------------------------------------------------

# Exercise 8 - Create agent_config(**kwargs) returning the config dictionary.

def agent_config(**kwargs):
    return kwargs

config = agent_config(
    name='research-agent', 
    model='llama3', 
    temperature=0.2
)

print(config)

print() # ---------------------------------------------------------------------------------------------------

# Exercise 9 - Create safe_divide(a, b) handling division by zero.

def safe_divide(a, b):
    if b == 0:
        return 'Cannot divide by zero'
    return a / b

print(safe_divide(10, 2))
print(safe_divide(10, 0))

print() # ---------------------------------------------------------------------------------------------------

# Exercise 10 - Create search_tool(query, top_k=3) returning query, top_k, status, and an empty results list.

def search_tool(query, top_k=3):
    return {
        'query': query,
        'top_k': top_k,
        'status': 'success',
        'results': []
    }

result1 = search_tool("What is Python?")
result2 = search_tool("What is Agentic AI?", top_k=5)

print(result1)
print(result2)

# -----------------------------------------------------------------------------------------------------------

# Quick Quiz

""" 
    1. In def greet(name), what is name?

        Ans: Parameter

    2. In greet('Sathish'), what is 'Sathish'?

        Ans: Argument

    3. What is returned if there is no explicit return value?

        Ans: None

    4. What should you use when another function needs the result?

        Ans: return

    5. What does *args collect?

        Ans: Extra positional arguments in a tuple

    6. What does **kwargs collect?

        Ans: Extra keyword arguments in a dictionary

    7. Can a function return a dictionary?

        Ans: Yes

    8. What happens immediately after return executes?

        Ans: The current function call ends
        
    9. What is a safe default for a parameter that may need a new list?

        Ans: None, then create the list inside
        
    10. Why are dictionary outputs useful for tools?

        Ans: Named fields make outputs explicit and predictable
"""