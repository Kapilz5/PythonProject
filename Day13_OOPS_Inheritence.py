'''Pillar 3: Inheritance & super()
Inheritance allows a child class to inherit attributes and methods from a parent class. The super() function allows access to parent methods.'''

'''1. Single           2. Multilevel        3. Hierarchical
   Parent               Grandparent           Parent
     │                      │                ┌───┴───┐
     ▼                      ▼                ▼       ▼
   Child                  Parent           Child1  Child2
                            │
                            ▼
                          Child

 4. Multiple         5. Hybrid
  Parent1  Parent2       Mix of Multiple + Multilevel
     └───┬───┘           Inheritance structures.
         ▼
       Child'''

'''Advanced super() Usage & Extending Parent Methods
super() allows a child class to call methods from its parent class. This is used not only in __init__, but also to extend regular methods:'''
#Example1
# Parent Class
class Person:
    def __init__(self, name):
        self.name = name

    def introduce(self):
        return f"Hi, I am {self.name}."

# Child Class
class Developer(Person):
    def __init__(self, name, language):
        super().__init__(name)  # Calls Parent's __init__
        self.language = language

    # Overriding Method
    def introduce(self):
        return f"Hi, I am {self.name} and I code in {self.language}."

dev = Developer("Kapil", "Python")
print(dev.introduce())  # Output: Hi, I am Kapil and I code in Python.


'''3.2 Multiple Inheritance & The Diamond Problem
When a child class inherits from two parent classes that share a common base ancestor class, it forms a Diamond Structure:

Plaintext
       Base Class (A)
        ┌───┴───┐
        ▼       ▼
    Parent1   Parent2  (Both override the same method)
    (B)       (C)
        └───┬───┘
            ▼
        Child (D)
If both B and C define the same method name, which one does D run?

3.3 Method Resolution Order (MRO) & C3 Linearization
Python resolves conflicts in Multiple Inheritance using the C3 Linearization Algorithm (MRO). It traverses classes from Left to Right and Depth-First, ensuring base classes are inspected after derived classes.

You can inspect any class's lookup order using:

ClassName.mro()

ClassName.__mro__'''

#Example2
class A:
    def show(self):
        print("Show from Class A")

class B(A):
    def show(self):
        print("Show from Class B")

class C(A):
    def show(self):
        print("Show from Class C")

class D(B, C):
    pass

obj = D()
obj.show()  # Output: Show from Class B (B is listed first in D(B, C))

# Inspecting MRO Lookup Sequence:
print(D.mro())
# Output: [<class '__main__.D'>, <class '__main__.B'>, <class '__main__.C'>, <class '__main__.A'>, <class 'object'>]


'''Type Inspection Helpers: isinstance() & issubclass()
Python


print(isinstance(dev, Developer))   # True (dev is an instance of Developer)
print(isinstance(dev, Person))      # True (Developer inherits from Person)
print(issubclass(Developer, Person)) # True (Developer is a subclass of Person)
print(issubclass(Person, Developer)) # False'''
#Example3
class Person:
    def __init__(self, name):
        self.name = name

    def introduce(self):
        return f"Hi, I am {self.name}."

class Developer(Person):
    def __init__(self, name, language):
        super().__init__(name)  # Executes Person.__init__
        self.language = language

    def introduce(self):
        # Extend Parent method instead of completely replacing it
        base_intro = super().introduce()
        return f"{base_intro} And I code in {self.language}."

dev = Developer("Kapil", "Python")
print(dev.introduce())
# Output: Hi, I am Kapil. And I code in Python.

#mro()