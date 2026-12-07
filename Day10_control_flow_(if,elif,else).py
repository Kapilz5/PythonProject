#Fundamental Structure & Indentation Rule
score = 85

if score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")  # Executed!
elif score >= 70:
    print("Grade: C")
else:
    print("Grade: F")

#Comparison & Logical Operators
age = 22
has_id = True

# Logical AND + Comparison
if age >= 18 and has_id:
    print("Entry allowed")

# Membership check
allowed_roles = ["admin", "editor"]
user_role = "admin"

if user_role in allowed_roles:
    print("Access granted")


#Truthy and Falsy Evaluations
cart = ["laptop", "mouse"]

# Truthy check (Evaluates to True if list is non-empty)
if cart:
    print(f"Items in cart: {len(cart)}")
else:
    print("Cart is empty")

#Single-Line Ternary Conditional Operator
age = 20
status = "Adult" if age >= 18 else "Minor"
print(status)  # Output: Adult

print("Access granted") if user_role in allowed_roles else print("Access denied")

