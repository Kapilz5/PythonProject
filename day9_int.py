#common operation and literals

'''
# 1. Declarations & Number Bases
dec = 100            # Standard Base-10 integer
bin_num = 0b1010     # Binary literal (Prefix: 0b) -> 10
oct_num = 0o12       # Octal literal (Prefix: 0o) -> 10
hex_num = 0xA        # Hexadecimal literal (Prefix: 0x) -> 10
large_num = 1_000_000  # Underscores for visual readability
print(large_num,type(large_num))

# 2. Conversion
x = int("42")        # Convert string to integer: 42
y = int(3.99)        # Truncates decimal part towards zero: 3
print(x,y)

# 3. Key Methods & Utility Functions
val = -25
print(abs(val))              # Output: 25 (Absolute value)
print(pow(2, 3))             # Output: 8 (Equivalent to 2 ** 3)
print(divmod(10, 3))         # Output: (3, 1) -> Returns (floor quotient, remainder)

num = pow(10,10)
print(num.bit_length())      # Output: 4 (Number of bits required to represent 16 in binary: 10000)
'''

import math

# 1. Declarations
pi = 3.14159
sci = 1.5e-3                 # Scientific notation: 0.0015
pos_inf = float("inf")       # Infinity
nan_val = float("nan")       # Not-a-Number

print(pos_inf,nan_val)
# 2. Conversions & Rounding
f = float(5)                 # Converts int to float: 5.0
r = round(3.14159, 2)        # Round to ndigits: 3.14

# 3. Utility Methods & Checking Special Values
print(math.isnan(nan_val))   # Output: True
print(math.isinf(pos_inf))   # Output: True

# .is_integer(): Checks if the float represents a whole number without fractional part
print((4.0).is_integer())    # Output: True
print((4.5).is_integer())    # Output: False

text = "  Python Programming  "

# 1. Slicing & Case Formatting
print(text[2:8])             # Slicing: "Python"
print(text.lower())          # "  python programming  "
print(text.upper())          # "  PYTHON PROGRAMMING  "
print(text.strip())          # Removes leading/trailing whitespace: "Python Programming"

# 2. Searching & Modifying
msg = "hello world"
print(msg.startswith("hello")) # True
print(msg.endswith("world"))   # True
print(msg.find("world"))       # Output: 6 (Returns index, or -1 if missing)
print(msg.replace("world", "Python")) # Output: "hello Python"

# 3. Splitting & Joining (CRITICAL)
csv_line = "apple,banana,cherry"
fruits_list = csv_line.split(",")    # Splits text into list: ['apple', 'banana', 'cherry']
rejoined_text = " - ".join(fruits_list) # Merges list into text: "apple - banana - cherry"

# 4. Character Classification
print("12345".isdigit())      # Output: True
print("Python".isalpha())      # Output: True
print("abc123".isalnum())      # Output: True

# 5. String Formatting (f-strings)
name, score = "Kapil", 95.5
formatted = print(f"Student: {name}, Score: {score:.3f}")  # Output: Student: Kapil, Score: 95.5

#abs(), pow(), divmod,bit_length(), isnan, isinf, is_integer, lower(), upper(),strip(), startswith(), endswith(), find(), replace()
#split(), join(), isdigit(), isalpha(), isalnum()