''''
Multilevel inheritance is a type of inheritance in object-oriented programming 
where a class is derived from another derived class. In this hierarchy, a child class 
inherits from a parent class, and then another class inherits from that child class, 
forming a chain of inheritance.

For example:

Class A is the base class.
Class B inherits from Class A.
Class C inherits from Class B.
This allows Class C to access members of both Class A and Class B.

Example from your code:
In your provided code:

Employee is the base class.
code inherits from Employee.
Programming inherits from code.

'''

# Multilevel Inheritance Example
class Employee:
    company = "Tech Corp"  # Class variable
    def show(self):
        print(f"Company: {self.company}")
        
class code(Employee):
    programming = "Python"  # Instance variable
    def coding(self):
        print(f"Programming language: {self.programming}")        

class Programming(code):  # Inheriting from Employee class
    company = "Code Inc"  # Overriding class variable
    def showprogramming(self):
        print(f"Programming language at {self.company} is {self.programming}")


a = Employee()        
b = code()
c = Programming()
# print(a.company)  # Accessing class variable from Employee class
# print(c.company)  # Accessing overridden class variable from Programming class
a.show()  # Calling method from Employee class
b.coding()  # Calling method from code class
c.showprogramming()  # Calling method from Programming class

