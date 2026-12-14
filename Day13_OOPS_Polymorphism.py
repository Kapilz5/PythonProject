'''PILLAR 4: Polymorphism & Dynamic Duck Typing
Polymorphism ("Many Forms") allows different classes to implement methods with the exact same name, letting objects be used interchangeably.

4.1 Python's Philosophy: "Duck Typing"
Python relies on Duck Typing ("If it walks like a duck and quacks like a duck, it's a duck"). A function does not inspect an object's rigid class type—it only checks if the object possesses the required method at runtime:'''

#Example1
class PDFExporter:
    def export(self):
        return "Exporting data to PDF..."

class CSVExporter:
    def export(self):
        return "Exporting data to CSV..."

class HTMLExporter:
    def export(self):
        return "Exporting data to HTML..."

# Polymorphic Function (Accepts any object containing an .export() method)
def generate_report(exporter_instance):
    print(exporter_instance.export())

generate_report(PDFExporter())  # Output: Exporting data to PDF...
generate_report(CSVExporter())  # Output: Exporting data to CSV...

'''4.2 Method Overriding vs. Method Overloading
Polymorphism Type : Description : Python Support
Method Overriding : Subclass re-defines a method inherited from its parent. : ✅ Full Native Support
Method Overloading : Defining multiple methods with the same name but different parameters inside the same class. : ❌ Not Supported directly (The last defined method overwrites earlier ones).

Simulating Method Overloading in Python
Because Python does not support native method overloading by signature, we simulate it using default arguments or *args:'''

#Example2
class Geometry:
    # Simulating overloading using default parameters
    def area(self, a, b=None):
        if b is not None:
            return a * b  # Rectangle Area
        return a * a      # Square Area

geo = Geometry()
print(geo.area(5))     # Output: 25 (Square)
print(geo.area(5, 10)) # Output: 50 (Rectangle)

'''Operator Overloading (Dunder Methods)
Python allows custom classes to override built-in operators (+, -, ==, <, len()) by implementing special Dunder (Double Underscore) methods:'''


class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    # Overloading the + operator (__add__)
    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    # Overloading the == operator (__eq__)
    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    # String Representation (__repr__)
    def __repr__(self):
        return f"Vector({self.x}, {self.y})"

v1 = Vector(2, 3)
v2 = Vector(4, 5)

v3 = v1 + v2
print(v3)          # Output: Vector(6, 8)
print(v1 == v2)    # Output: False