
# Create class
class Student:
    
    # default constructors
    def __init__(self):
        print("Adding new student in database..")
        pass
    
    # parameterized constructors
    def __init__(self, fullname, marks):
        self.name = fullname
        self.marks = marks
        print("Adding new student in database..")
    

#Creating object
s1 = Student("Karan",55)
print(s1.name,s1.marks)

s2= Student("Arjun", 66)
print(s2.name, s2.marks)

# # +++++++++++++++++++++++++++++++++++++++++++++++++++
# class cars:
#     color = "blue"
    
# car1 = cars()
# print(car1.color)
# print(car1.brand)

# +++++++++++++++++++++++++++++++++++++++þ+++++++++++++++


