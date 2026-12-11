# Day 9 - Function Arguments & Return Values

# Debugging practice

# Bug 1 - missing return

# def multiply(a, b):
#     result = a * b

# value = multiply(3, 4)
# print(value) # None

def multiply(a, b):
    result = a * b
    return result

value = multiply(3, 4)
print(value)

print() # -----------------------------------------------------------------------------------

# Bug 2 - duplicate argument

# def greet(name, topic):
#     return f'{name}: {topic}'

# greet('Sathish', name='Kumar', topic='AI') # TypeError: multiple values for argument 'name'

def greet(name, topic):
    return f"{name}: {topic}"

print(greet("Sathish", "AI"))

# -------------------------------------------------------------------------------------------

# Bug 3 - bad default ordering

# Invalid
# def search(top_k=3, query):
    # pass

# Good
def search(query, top_k=3):
    pass