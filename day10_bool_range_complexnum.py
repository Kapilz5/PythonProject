'''Falsy Objects in Python (Everything Else is Truthy)
Category Values evaluating to False
Constants False, None
Numeric Zeros 0, 0.0, 0j, Decimal(0)
Empty Sequences "" (empty str), [] (empty list), () (empty tuple), range(0)
Empty Collections {} (empty dict), set() (empty set)
'''

# Boolean Evaluation & Short-Circuit Logic
print(bool(""))              # Output: False (empty string)
print(bool([1, 2]))          # Output: True (non-empty list)

# Logical Operators (and, or, not)
print(True and False)        # False
print(True or False)         # True
print(not True)              # False

#A complex number represents numbers with a real and an imaginary part (written as a + bj, where j represents $\sqrt{-1}$).
z = 3 + 4j                   # Declaring complex literal

# Accessing real and imaginary parts (returns float)
print(z.real)                # Output: 3.0
print(z.imag)                # Output: 4.0

# Conjugate & Absolute Value (Magnitude)
print(z.conjugate())         # Output: (3-4j)
print(abs(z))                # Output: 5.0 (Calculates sqrt(3^2 + 4^2))

#NoneType has exactly one instance: None. It represents the explicit absence of a value or an uninitialized variable state.
def fetch_data():
    # Functions without an explicit return statement return None by default
    pass

result = fetch_data()

# Correct way to check for None
if result is None:
    print("No data was returned!")

# Incorrect comparison (Avoid using == None)
if result == None:  # Works, but against PEP 8 style guidelines
    pass


#range
# 1. range(stop) -> Default start=0, step=1
r1 = range(5)                 # Represents integers: 0, 1, 2, 3, 4

# 2. range(start, stop) -> Default step=1
r2 = range(2, 6)              # Represents integers: 2, 3, 4, 5

# 3. range(start, stop, step) -> Custom positive step
r3 = range(0, 10, 2)          # Represents integers: 0, 2, 4, 6, 8

# 4. range(start, stop, step) -> Negative step (Counting Backward)
r4 = range(10, 0, -2)         # Represents integers: 10, 8, 6, 4, 2

# 5. Empty Ranges
r5 = range(5, 2)              # Empty! (start > stop with default positive step)
r6 = range(0, 5, -1)          # Empty! (start < stop with negative step)

#Printing a range directly displays its object representation (range(0, 5)), not the list of numbers:
limit = range(5)
print(limit)                  # Output: range(0, 5)

# Method 1: Convert to a list or tuple
print(list(limit))            # Output: [0, 1, 2, 3, 4]
print(tuple(limit))           # Output: (0, 1, 2, 3, 4)

# Method 2: Unpack using Asterisk (*) inside print()
print(*range(5))              # Output: 0 1 2 3 4

# Method 3: Loop through lazily (Most memory efficient)
for num in range(3):
    print(num, end=" ")       # Output: 0 1 2

print("line")

#Even though range calculates values on the fly, Python optimizes key sequence operations:
r = range(10, 100, 5)         # 10, 15, 20, ..., 95

# 1. Constant Time O(1) Indexing
print(r[0])                   # Output: 10 (First number)
print(r[-1])                  # Output: 95 (Last number)

# 2. Constant Time O(1) Slicing (Returns another range object)
sub_r = r[2:6]
print(sub_r)                  # Output: range(20, 40, 5)
print(list(sub_r))            # Output: [20, 25, 30, 35]

# 3. Fast O(1) Membership Testing (in / not in)
# Python calculates mathematical bounds rather than stepping through values one-by-one!
print(25 in r)                # Output: True
print(26 in r)                # Output: False (Not matching step sequence)

# 4. Length & Utility
print(len(r))                 # Output: 18
print(min(r))                 # Output: 10
print(max(r))                 # Output: 95