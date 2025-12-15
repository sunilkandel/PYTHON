#Functions under the class is called methods


class Student:
    name = "Suneel Kandel"
    collage_name = "Infomax collage"
    
    def __init__ (self, name, marks):
        self.name = name
        self.marks = marks
        
    def hello(self):
        print(f"Hello {self.name}, welcome to {self.collage_name}.")
        
    def getMarks(self):
        return f"Your marks is {self.marks}."
    

s1 = Student("Hero Honda", 99) 
s1.hello()
print(s1.getMarks())
