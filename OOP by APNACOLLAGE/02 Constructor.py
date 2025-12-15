#Constructors like __init__, __call__, __add__


#Creating Class
class Student:
    name = "Suneel Kandel"
    
    Collage_name = "Infomax Collage of IT and Management."   #Class Attribute
    # Stores in memory for only once. Collage name will be same for all students unlike name/ marks.
    
    
    #Created a constructor or Default Constructor
    def __init__(self):
        # self.welcome = "Welcome to our collage"
        print("Adding new student in our collage.")
        
    #Parameterized Constructor
    def __init__(self, name, marks): # Self means self.
        #Init function always run in top priority.
        
        self.name = name  #object attribute  && object > class
        self.marks = marks
        print("Adding New Student in database.. ")
    
    
#Creating Object (instance)
s1 = Student("Suneel", 90)
print(f"Welcome! {s1.name}. You have got {s1.marks}")


# It will give the value of Object attribute if we access by variable
s3 = Student("Rahul", 49)
print(f"Welcome! {s3.name}. You have got {s3.marks}. Your are registered in {s3.Collage_name}")


#It wil give the value of class attribute if we directly access by class name
print(Student.name, Student.Collage_name)