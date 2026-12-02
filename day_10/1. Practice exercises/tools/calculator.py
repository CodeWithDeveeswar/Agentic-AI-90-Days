def calculate(a, b, operation="add"):
    if operation == "add":
        return a + b
    
    elif operation == "sub":
        return a - b  
      
    else:
        return "Unsupported operation"