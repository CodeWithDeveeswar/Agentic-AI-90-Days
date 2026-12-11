# Day 9 - Function Arguments & Return Values

# Three-level challenge

# Level 1 - Easy

# Create introduce(name, topic="Agentic AI") and return a sentence.

def introduce(name, topic="Agentic AI"):
    return f'{name} is learning {topic}'

print(introduce("Devesh"))
print(introduce("Akilan", "RAG"))

print() # ---------------------------------------------------------------------------------------------------------

# Level 2 - Modify

# Create create_user(name, level="Beginner", active=True) and return a dictionary.

def create_user(name, level="Beginner", active=True):
    return {
        'name': name,
        'level': level,
        'active': active
    }

print(create_user("Devesh"))
print(create_user("Akilan", "Advanced", False))

print() # ---------------------------------------------------------------------------------------------------------

# Level 3 - Agentic AI

# Create execute_tool(tool, query, top_k=3). 
# Return a search-style dictionary for search, a message for calculator, and an error dictionary for unknown tools.

def execute_tool(tool, query, top_k=3):
    if tool == 'search':
        return {
            'status': 'success',
            'tool': 'search',
            'query': query,
            'top_k': top_k,
            'message': f'Searching for: {query}'
        }

    elif tool == 'calculator':
        return {
            'status': 'success',
            'tool': 'calculator',
            'message': f'Calculator received input: {query}'
        }

    else:
        return {
            'status': 'error',
            'message': f'Unknown tool: {tool}'
        }

print(execute_tool('search', 'What is RAG?'))
print(execute_tool('calculator', '10 * 5'))
print(execute_tool('weather', 'Coimbatore weather'))