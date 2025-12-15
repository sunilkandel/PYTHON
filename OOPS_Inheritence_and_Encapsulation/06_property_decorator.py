'''
The @classmethod is a method that is bound to the class and not the instance of the class.
    It can modify class state that applies across all instances of the class.
    It can be called using the class name or instance name. 
    It takes cls as the first parameter instead of self.

The @property decorator in Python is used to define a method as a property,
    allowing you to access it like an attribute. 

The @name.setter decorator is used to define a setter method for the property,
    enabling you to set the value of the property.
    
'''



class Company:
    s = 22  # Class variable
    
    @classmethod # Class method cannot access instance variable
    def value(cls):
        print(f"The value of class attributes is : {cls.s}")  #Output: 22  not 33
        # print(f"The value of instance attributes is : {self.a}")  #Output: AttributeError: 'type' object has no attribute 'a'
    
    '''
    Getter (@property):

    When a.name is accessed, the name method is called,
    and it returns the full name (fname + lname).
    '''
    @property  # Property decorator to access instance variable
    def name(self):
        return f"{self.fname} {self.lname}"  # Returns a set of first and last name
    
    '''
    Setter (@name.setter):

    When a.name = "John Doe" is executed, the name setter method is called.
    It splits the string "John Doe" into fname = "John" and lname = "Doe".
    '''
    @name.setter  # Setter method to set instance variable
    def name(self,value):
        self.fname = value.split(" ")[0]
        self.lname = value.split(" ")[1]
    
    
a = Company()
# a.s = 33  # Instance variable

a.value()  # Calling method from Company class

a.name = "John Doe"  # Setting name using setter method
print(a.fname)  # Accessing name using property method
print(a.lname)  # Accessing name using property method