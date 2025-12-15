#  Method


# Create class
class Student:
    collage_name= "Infomax collage"
    
    # parameterized constructors
    def __init__(self, fullname, marks):
        self.name = fullname
        self.marks = marks
    
    def welcome(self):
        print("welcome students.", self.name)
    
    def get_marks(self):
        return self.marks

#Creating object
s1 = Student("Karan",55)
s1.welcome()
print(s1.get_marks())

# print(s1.collage_name)