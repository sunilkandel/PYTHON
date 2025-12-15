class Employee:

    def __init__(self, name, salary, language):
        self.name = name
        self.salary = salary
        self.language = language
        print(F"My name is {self.name}\n My salary is {self.salary}\n My language is {self.language}")
    
sunil = Employee("Harry", 12000000, "Python")