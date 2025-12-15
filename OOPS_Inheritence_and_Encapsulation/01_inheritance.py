'''
Inheritance is a fundamental concept in object-oriented programming (OOP) 
that allows a class (called the child or derived class) to inherit attributes 
and methods from another class (called the parent or base class).

This promotes code reuse and establishes a relationship between classes.
'''

class Employee:
    company = "Tech Corp"  # Class variable
    programming = "Python"  # Instance variable
    def show(self):
        print(f"Company: {self.company}")
        
class Programming(Employee):  # Inheriting from Employee class
    company = "Code Inc"  # Overriding class variable
    def showprogramming(self):
        print(f"Programming language at {self.company} is {self.programming}")


a = Employee()        
b = Programming()
print(a.company)  # Accessing class variable from Employee class
print(b.company)  # Accessing overridden class variable from Programming class
a.show()  # Calling method from Employee class
b.showprogramming()  # Calling method from Programming class


