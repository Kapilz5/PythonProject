from decimal import Decimal
a=1
b="like"

c=0.1
d=0.2
print(f"number is :",a,b)
print(c+d)
print(round(c+d,1))
print(Decimal(str(c)) + Decimal(str(d)))