'''Pillar 2: Abstraction
Abstraction exposes only essential features while hiding background implementation details. In Python, this is achieved using the abc (Abstract Base Classes) module.'''

'''2.1 Abstract Base Classes (abc Module)
Python uses the built-in abc module to create Abstract Base Classes (ABC):

Un-instantiable Base Class: You cannot create an object directly from an abstract class.

Enforced Design Contracts: Any child subclass must implement all @abstractmethod definitions; otherwise, Python prevents the subclass from being instantiated.'''
#Example1
from abc import ABC, abstractmethod

# Abstract Base Class (Blueprint Contract)
class PaymentProcessor(ABC):

    @abstractmethod
    def process_payment(self, amount):
        """Must be overridden by all concrete payment child classes!"""
        pass

    @abstractmethod
    def refund(self, transaction_id):
        pass

# Subclass implementing the contract completely
class UPIPayment(PaymentProcessor):
    def process_payment(self, amount):
        return f"Processing UPI payment of ${amount}"

    def refund(self, transaction_id):
        return f"Refunding UPI transaction {transaction_id}"

# p = PaymentProcessor()  # 💥 TypeError: Can't instantiate abstract class PaymentProcessor

upi = UPIPayment()
print(upi.process_payment(1500))  # Output: Processing UPI payment of $1500

#Example2
from abc import ABC, abstractmethod

# Abstract Base Class
class Shape(ABC):
    @abstractmethod
    def area(self):
        """Must be implemented by subclasses!"""
        pass

class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side ** 2

# s = Shape()   # 💥 Raises TypeError: Cannot instantiate abstract class Shape!
sq = Square(5)
print(sq.area()) # Output: 16

'''2.2 Concrete Methods inside Abstract Base Classes
Abstract classes can also contain standard (concrete) methods that provide shared logic across all subclasses:'''

#Example3
class DatabaseAdapter(ABC):

    @abstractmethod
    def connect(self):
        pass

    # Concrete Method (Shared logic for all child classes)
    def log_query(self, query):
        print(f"[DB LOG]: Executing query -> {query}")