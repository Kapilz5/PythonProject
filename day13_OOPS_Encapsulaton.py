'''Master Reference: Object-Oriented Programming (OOP)
Object-Oriented Programming (OOP) is a programming paradigm based on the concept of "objects", which contain data in the form of attributes (properties/variables) and code in the form of methods (functions).

1. Classes, Objects, and the __init__ Constructor
Class (class): A blueprint or template for creating objects.

Object (Instance): A specific realization of a class allocated in memory.

__init__(): The constructor method automatically called when a new instance is created.

self: A reference to the current instance of the class (must be passed as the first parameter to instance methods).'''

#example1
class Student:
    # Class Attribute (Shared across ALL instances)
    school_name = "ABC Academy"

    def __init__(self, name, score):
        # Instance Attributes (Unique to EACH object)
        self.name = name
        self.score = score

    # Instance Method
    def display_info(self):
        return f"Student: {self.name}, Score: {self.score}, School: {Student.school_name}"

# Creating Instances (Objects)
s1 = Student("Kapil", 95)
s2 = Student("Alice", 88)

print(s1.display_info())  # Output: Student: Kapil, Score: 95, School: ABC Academy


#example2
class Car:
    def start_engine(self):  # ❌ 'self' nahi likha
        print("Engine started!")

car1 = Car()
car1.start_engine()
# 💥 TypeError: Car.start_engine() takes 0 positional arguments but 1 was given

'''Pillar 1: Encapsulation (Data Hiding)
Encapsulation wraps data (attributes) and methods into a single unit and restricts direct access to internal components.

Python uses naming conventions for access control:

Public (name): Accessible from anywhere.

Protected (_name): Hint for internal use; accessible within class and subclasses.

Private (__name): Triggers Name Mangling (_ClassName__attributeName); not directly accessible from outside the class.'''

class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner          # Public
        self.__balance = balance    # Private (Name-mangled)

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def get_balance(self):
        return self.__balance       # Controlled Access

account = BankAccount("Kapil", 1000)
account.deposit(500)
print(account.get_balance())        # Output: 1500
# print(account.__balance)          # 💥 Raises AttributeError!

'''1.3 Getter, Setter & @property Decorators (Pythonic Encapsulation)
Instead of using explicit get_balance() and set_balance() methods like Java, Python uses the @property decorator for clean, attribute-style access with built-in validation logic:'''

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.__salary = salary  # Private attribute

    # Getter Decorator
    @property
    def salary(self):
        """Getter: Enables read access like an attribute."""
        return self.__salary

    # Setter Decorator
    @salary.setter
    def salary(self, new_salary):
        """Setter: Intercepts reassignment with validation logic."""
        if new_salary < 0:
            raise ValueError("Salary cannot be negative!")
        self.__salary = new_salary

emp = Employee("Kapil", 50000)

# Accessing like an attribute (triggers @property getter)
print(emp.salary)  # Output: 50000

# Reassigning like an attribute (triggers @salary.setter)
emp.salary = 65000
print(emp.salary)  # Output: 65000

# emp.salary = -1000  # 💥 Raises ValueError: Salary cannot be negative!

'''Part 1: Code Ki Ek-Ek Line Ka Matlabclass Employee: — Employee naam ka blueprint (class) define kiya gaya.def __init__(self, name, salary): — Constructor method, jo naya object bante hi automatic chalta hai.self.name = name — Public attribute name banaya.self.__salary = salary — Private attribute __salary banaya. Double underscore __ ki wajah se Python iska naam andar hi andar badal kar _Employee__salary kar deta hai (Name Mangling), taaki bahar se koi emp.__salary likh kar direct access na kar sake.@property — Yeh ek built-in decorator hai jo iske neeche likhe salary(self) method ko ek Getter (read-only attribute) mein badal deta hai. Iska matlab: ab aapko emp.salary() (brackets ke saath) call karne ki zaroorat nahi, aap seedha emp.salary likhenge aur yeh method automatic chal jayega.def salary(self): return self.__salary — Yeh Getter method hai jo andar ke private __salary ki value nikaal kar bahar deta hai.@salary.setter — Jab aapne @property se salary bana liya, toh Python automatic aapko @salary.setter decorator deta hai. Yeh decorator emp.salary = <value> (assignment) ko intercept karta hai (rok kar check karta hai).def salary(self, new_salary): — Yeh Setter method hai. Jab bhi aap emp.salary = 65000 likhte hain, toh 65000 iske new_salary parameter mein chala jaata hai.if new_salary < 0: — Validation check: kya nayi salary negative (0 se kam) hai?raise ValueError("Salary cannot be negative!") — Agar negative hai, toh program ko turant error dekar rok deta hai aur galat salary save nahi hone deta.self.__salary = new_salary — Agar value valid (>= 0) hai, toh private variable __salary ko nayi value se update kar deta hai.
Part 2: Exact Step-by-Step Execution OrderJab aap is poori script ko run karte hain, toh Python line-by-line is order mein kaam karta hai:Class Definition (Lines 1–17):Python class Employee: ko padhta hai aur memory mein Employee blueprint bana leta hai (abhi andar ka koi method execute nahi hota, sirf register hota hai).salary naam ka ek property descriptor register hota hai jisme Getter aur Setter dono jud jaate hain.Object Creation — emp = Employee("Kapil", 50000):RAM mein Employee ka ek naya object emp banta hai.Automatic __init__(emp, "Kapil", 50000) call hota hai.emp.name = "Kapil" aur emp._Employee__salary = 50000 memory mein save ho jaate hain.Reading Attribute — print(emp.salary) (First Print):Python dekhta hai ki salary koi normal variable nahi, balki @property hai.Python automatic Getter method (def salary(self):) ko call karta hai.Getter self.__salary (50000) return karta hai, aur print() screen par 50000 dikha deta hai.Updating Attribute — emp.salary = 65000:Python dekhta hai ki emp.salary par = (assignment) ho raha hai.Python automatic @salary.setter method (def salary(self, new_salary):) ko call karta hai aur new_salary mein 65000 bhejta hai.Setter check karta hai: if 65000 < 0: $\rightarrow$ False.Agli line chalti hai: self.__salary = 65000 (private salary update hokar 65000 ho gayi).Reading Updated Attribute — print(emp.salary) (Second Print):Dobara Getter method (@property) automatic trigger hota hai.Updated value 65000 return hoti hai aur screen par print hoti hai.Agar emp.salary = -1000 Uncomment Karein Toh Kya Hoga?Assignment (=) dekhte hi @salary.setter trigger hoga (new_salary = -1000).if -1000 < 0: $\rightarrow$ True ho jayega.Turant raise ValueError("Salary cannot be negative!") chalega, program wahin crash/stop ho jayega, aur 65000 surakshit bacha rahega (overwrite nahi hoga)!'''


'''Protected (_name) — "Warning: Internal Use Only"
Kya Hota Hai? Single underscore _ lagane se Python behind-the-scenes kuch bhi nahi badalta. Yeh sirf doosre developers (aur PyCharm jaise IDEs) ke liye ek ishara (convention) hai ki: "Yeh variable/method class aur uski child classes (subclasses) ke andar use karne ke liye hai, bahar se mat chhedna."

Direct Access: Agar aap bahar se obj._name access karenge, toh koi error nahi aayega — woh aasaani se print ya modify ho jayega (bas PyCharm ek yellow warning highlight dikha dega).'''

class Parent:
    def __init__(self):
        self._protected_var = 100  # Sirf ek hint/convention

class Child(Parent):
    def show(self):
        print(self._protected_var) # Subclass mein aasaani se use ho sakta hai

obj = Child()
obj.show()                  # Output: 100
print(obj._protected_var)   # Output: 100 (Bahar se bhi chal gaya, koi error nahi!)

'''Private (__name) — "Name Mangling (Naam Badal Dena)"
Kya Hota Hai? Jab aap double underscore __ lagate hain (aur aakhir mein double underscore nahi lagate), toh Python Name Mangling trigger karta hai — yani Python automatically us variable ka naam badal kar _ClassName__attributeName kar deta hai.

Direct Access: Agar aap bahar se ya subclass se obj.__private_var likhenge, toh Python AttributeError dega kyunki us naam ka variable memory mein exist hi nahi karta (uska naam badal chuka hai).'''

class BankAccount:
    def __init__(self):
        self.__balance = 5000  # Python ne iska naam '_BankAccount__balance' kar diya

acc = BankAccount()

# 1. Direct access fail hoga:
# print(acc.__balance)  # 💥 AttributeError: 'BankAccount' object has no attribute '__balance'

# 2. Lekin Name-Mangled naam se abhi bhi accessible hai (Emergency backdoor):
print(acc._BankAccount__balance)  # Output: 5000