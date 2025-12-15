'''
-Class method is a method that is bound to the class and not the instance of the class. 
-It can modify class state that applies across all instances of the class. 
-It can be called using the class name or instance name. It takes cls as the first parameter instead of self.
-It is defined using the @classmethod decorator. Class methods can be used for factory methods,
 which instantiate instances of the class, or for methods that need to access or modify class-level data.
'''
class Company:
    s = 22  # Class variable
    
    @classmethod # Class method cannot access instance variable
    def value(cls):
        print(f"The value of class attributes is : {cls.s}")  #Output: 22  not 33
        # print(f"The value of instance attributes is : {self.a}")  #Output: AttributeError: 'type' object has no attribute 'a'
        
a = Company()
a.s = 33  # Instance variable
a.value()  # Calling method from Company class