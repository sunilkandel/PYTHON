#Create a class that takes names and marks of 3subjects as an argument in constructor, then create a method to calculate an average marks

#We will be using marks as list


class Student:
    
    def __init__ (self, name, marks):
        self.name = name
        self.marks = marks
            
    
    def calculateAverage (self):
        return (self.marks[0] + self.marks[2] + self.marks[1] )/len(self.marks)
    
    
    
s1 = Student("Suneel Kandel", [99, 98, 97])
print(f"The average marks of {s1.name}: {s1.calculateAverage()}")

s1.name = "Ujwal Chhetri"
print(f"The average marks of {s1.name}: {s1.calculateAverage()}")
# s3 = Student()