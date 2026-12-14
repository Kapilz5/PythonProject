'''Defining & Calling Functions
Functions are defined using the def keyword, followed by the function name, parentheses (), and a colon :.'''

# Function Definition
def greet(name):
    """Docstring: Returns a personalized greeting string."""
    return f"Hello, {name}!"

# Function Call
message = greet("Kapil")
print(message)  # Output: Hello, Kapil!

#🔑 Return vs Print: return sends a value back to the caller and exits the function immediately. If a function lacks an explicit return statement, it returns None by default.

# 1. Default Parameters
def power(base, exponent=2):
    return base ** exponent

print(power(5))       # 25 (uses default exponent=2)
print(power(5, 3))    # 125

# 2. Arbitrary Arguments (*args and **kwargs)
def calculate_summary(title, *scores, **metadata):
    print(f"Title: {title}")
    print(f"Scores Tuple (*args): {scores}")
    print(f"Metadata Dict (**kwargs): {metadata}")

calculate_summary("Math Test", 85, 90, 95, student="Kapil", grade="A")

#The Default Argument Trap: Never use a mutable object (list, dict) as a default parameter value (e.g., def add_item(item, lst=[])). The default list is created once when the function is defined, so modifications persist across calls! Instead, use lst=None.


count = 0  # Global Scope

def update_counters():
    global count
    count += 1  # Modifies the Global variable directly

    total = 100  # Enclosing Scope for nested_func

    def nested_func():
        nonlocal total
        total += 50  # Modifies the Enclosing variable 'total'
        print(f"Nested Total: {total}")

    nested_func()

update_counters()
print(f"Global Count: {count}")

'''Anonymous Functions: lambda Expressions
A lambda function is a small, single-line anonymous function defined without using def.
Syntax: lambda arguments: expression'''

# Standard function vs Lambda equivalent
# def add(x, y): return x + y
add = lambda x, y: x + y
print(add(5, 3))  # Output: 8

# Best use-case: Inline sorting keys
students = [("Kapil", 85), ("Alice", 95), ("Bob", 75)]
students.sort(key=lambda s: s[1])  # Sort by score
print(students)  # [('Bob', 75), ('Kapil', 85), ('Alice', 95)]