#common operation and literals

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

num = pow(2,3)
print(num.bit_length())      # Output: 5 (Number of bits required to represent 16 in binary: 10000)

#abs(), pow(), divmod,bit_length()