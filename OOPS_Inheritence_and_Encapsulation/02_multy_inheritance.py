'''
Multiple inheritance is a type of inheritance in object-oriented programming 
where a class can inherit from more than one parent class. This allows the 
child class to access attributes and methods from all its parent classes.

Example from your code:
In the provided code:

Employee is one parent class.
code is another parent class.
Programming inherits from both Employee and code.

'''

class Employee:
    company = "Tech Corp"  # Class variable
    def show(self):
        print(f"Company: {self.company}")
        
class code:
    programming = "Python"  # Instance variable
    def coding(self):
        print(f"Programming language: {self.programming}")        

class Programming(Employee,code):  # Inheriting from Employee class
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


