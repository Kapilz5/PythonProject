try:
    # 1. Code that might trigger an exception
    numerator = 10
    denominator = int(input("Enter denominator: "))
    result = numerator / denominator

except ZeroDivisionError as e:
    # 2. Runs ONLY if a ZeroDivisionError occurs
    print(f"Error: Cannot divide by zero! ({e})")

except ValueError as e:
    # 3. Runs ONLY if invalid type conversion occurs (e.g., entering "abc")
    print(f"Error: Invalid integer input! ({e})")

except Exception as e:
    # 4. Catch-all for any other unhandled standard exception
    print(f"Unexpected error: {type(e).__name__} -> {e}")

else:
    # 5. Runs ONLY if NO exception was raised in the try block
    print(f"Success! Result: {result}")

finally:
    # 6. Runs ALWAYS, regardless of whether an exception occurred or not
    print("Execution complete (Cleanup phase).")

#Raise: You can deliberately throw an exception when validation logic fails using the raise keyword:
def set_age(age):
    if age < 0:
        # Manually triggering a built-in exception
        raise ValueError("Age cannot be a negative number!")
    print(f"Age set to: {age}")

try:
    set_age(-5)
except ValueError as err:
    print(f"Validation Error caught: {err}")

#You can define custom, domain-specific exception classes by inheriting from Python's built-in Exception class:
# Custom Exception Class
class InsufficientBalanceError(Exception):
    """Raised when a withdrawal exceeds available account balance."""
    pass

# Usage
balance = 100
withdrawal = 250

try:
    if withdrawal > balance:
        raise InsufficientBalanceError(f"Attempted to withdraw ${withdrawal}, but balance is ${balance}.")
except InsufficientBalanceError as err:
    print(f"Transaction Failed: {err}")