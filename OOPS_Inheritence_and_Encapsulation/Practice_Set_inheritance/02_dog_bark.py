class animals:
    pass

class pet(animals):
    pass

class dog(pet):
    
    #1st Technique
    def bark(self):
        print("Bow bow boww !!")
        
    '''
    OR
    
    '''    
    #2nd Technique
    @staticmethod   #if we use @staticmethod we don't need to take self as argument in other words    
    def bark_():     # we use @staticmethod when we don't want to use instance variable like (self)
        print("Bow bow boww !! 2")
        
d = dog()
d.bark()
d.bark_()