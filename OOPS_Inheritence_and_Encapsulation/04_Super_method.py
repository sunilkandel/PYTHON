
'''
Super inheritance refers to the use of the super() function in object-oriented programming 
to call methods or constructors of a parent class from a child class. This is particularly 
useful in inheritance hierarchies to ensure that the parent class's methods or constructors 
are executed, allowing the child class to build upon the functionality of the parent class.

Key Points:
super() Function:

It is used to call a method or constructor from the immediate parent class.
Ensures that the parent class's initialization or method logic is executed.
Use Case:

To avoid duplicating code in child classes.
To ensure proper initialization of parent class attributes or methods.
Example from your code:
In your provided code:

The code class inherits from Employee and uses super().__init__() to call the constructor of Employee.
The Programming class inherits from code and also uses super().__init__() to call the constructor of code, which in turn calls the constructor of Employee.

'''

class Employee:
    def __init__(self):
        self.company = "Tech Corp"
        self.programming = "Python"
        print(f"Company: {self.company}")
    A = 44
class code(Employee):  # Inheriting from Employee class
    def __init__(self):
        super().__init__()  # Call the constructor of the parent class
        print(f"Programming language: {self.programming}")
        # Instance variable
    B = 55

class Programming(code):  # Inheriting from Employee class
    def __init__(self):
        super().__init__()  # Call the constructor of the parent class
        print(f"Company: {self.company}")
        # Overriding class variable
    C = 66
    
    def showprogramming(self):
        print(f"Programming language at {self.company} is {self.programming}")

# a = Employee()
# b = code()
c = Programming()

print(c.A, c.B, c.C)


'''
OUTPUT:

Company: Tech Corp
Programming language: Python
Company: Tech Corp
44 55 66

'''
