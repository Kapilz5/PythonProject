'''How Format Specifications Work
The expression f"{value:.2f}" displays value with exactly two digits after the decimal point.

Inside the braces, each character has a specific role:

The colon : introduces the format specification
.2 selects two decimal places
f selects fixed-point presentation, which displays the number in decimal notation.
That means print(f"{12.5:.2f}") produces 12.50, while still leaving the initial value unchanged:'''

a = 12.5
b = 1
c = 0.1
d = 0.2

e = f"{a:.2f}"
print(e)
print(type(e))
f = f"{b:.4f}"
print(f)
g = f"{c+d:.2f}"
print(g)

'''How round() Differs from F-String Formatting
An expression like round(value, 2) gives you a numeric result you can use in further calculations.

Printing that result uses Python's usual number display, so trailing zeros are not guaranteed:

Example Code
value = 12.5

rounded_value = round(value, 2)
formatted_value = f"{value:.2f}"

print(rounded_value) # 12.5
print(formatted_value) # 12.50'''

h = round(a,2)
print(h)
print(type(h))
i = round(b,2)
print(i)
j = round(c+d,3)
print(j)