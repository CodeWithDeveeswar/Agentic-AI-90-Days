# Day 11 - Python Exception Handling

# Debugging exercises

# Debug 1

# try:
#     number = int("abc")
# except ZeroDivisionError:
#     print("Bad number")

# Question: Why is the exception not handled? Fix the exception type.

# Ans: The exception is not handled because int("abc") raises ValueError, not ZeroDivisionError.

try:
    number = int("abc")
except ValueError:
    print("Bad number") 

print() # --------------------------------------------------------------------------------------------

# Debug 2

# def divide(a, b):
#    try:
#       return a / b
#    finally:
#       return 0

# Question: Why is this dangerous? Rewrite it so real failures are not silently replaced by 0.

# Ans: return 0 in finally overrides actual results and hides exceptions; use except to handle errors.

def divide(a, b):
   try:
      return a / b
   except ZeroDivisionError:
      return None
   finally:
      print("Calculation finished")

print(divide(10, 0))

print() # --------------------------------------------------------------------------------------------

# Debug 3

# try:
#    data = {}
#    print(data["model"])
# except Exception:
#    pass

# Question: Rewrite this with a specific exception and a useful message.

# Ans: except Exception: pass silently ignores errors; use except KeyError with a useful message.

try:
   data = {}
   print(data["model"])
except KeyError:
   print("Error: 'model' key is missing")