# The method that doesn't use self parameter
# work at class level not object level
# Every method without @staticmethod is not static method


class Student:
    def __init__ (self, name):
        self.name = name
    
    
    def hello(self): 
        print ("Hello Dear Students, Welcome to our collage.")
        
        
    @staticmethod  # This is static method: No need to give self parameter (Works at class level)
    def hello():
        print ("Hello Dear Students, Welcome to our collage.")
        
        
Student.hello()