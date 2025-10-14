#!/usr/bin/env python3
"""
Demo script showing how the Python Auto Fix extension works
This file contains various Python code issues that the extension can detect and fix
"""

# =============================================================================
# COMMON PYTHON ISSUES THAT THE EXTENSION CAN DETECT AND FIX
# =============================================================================

# 1. Missing parentheses in print statements (Python 2 vs 3 syntax)
print 'Hello World'  # Should be: print('Hello World')
print x              # Should be: print(x)
print "Test"         # Should be: print("Test")

# 2. Missing colons in control structures
if x > 5             # Should be: if x > 5:
    print("x is greater than 5")

for i in range(10)   # Should be: for i in range(10):
    print(i)

while True           # Should be: while True:
    print("Infinite loop")

# 3. Missing colons in function and class definitions
def my_function()    # Should be: def my_function():
    return "Hello"

class MyClass()      # Should be: class MyClass():
    def __init__(self)  # Should be: def __init__(self):
        self.value = 0

# 4. Incorrect None comparisons
if x == None:        # Should be: if x is None:
    print("x is None")

if y != None:        # Should be: if y is not None:
    print("y is not None")

# 5. Mixed issues in a function
def problematic_function()
    if condition == None
        print 'Error occurred'
        for item in items
            print item

# 6. More complex examples
def calculate_sum(a, b)
    if a == None or b == None
        print 'Invalid input'
        return None
    
    result = a + b
    print 'Result:', result
    return result

class Calculator()
    def __init__(self)
        self.history = []
    
    def add(self, a, b)
        if a == None or b == None
            print 'Cannot add None values'
            return None
        
        result = a + b
        self.history.append(result)
        print 'Added:', result
        return result

# 7. Loop examples
def process_items()
    items = [1, 2, 3, 4, 5]
    
    for item in items
        if item == None
            print 'Skipping None item'
            continue
        
        print 'Processing item:', item

# 8. Conditional examples
def check_conditions(value)
    if value == None
        print 'Value is None'
    elif value > 10
        print 'Value is greater than 10'
    else
        print 'Value is 10 or less'

# =============================================================================
# HOW TO USE THE EXTENSION:
# =============================================================================
# 1. Install the extension in VS Codey
# 2. Open this file
# 3. The extension will automatically detect issues and show warnings
# 4. Click on the warning to see suggested fixes
# 5. Use Ctrl+. (Quick Fix) to apply the suggested fix
# 6. Or use the command palette to enable/disable the extension
