class Employee:
    name= "Sunil"
    language = "py"
    salary = 10000000
    
sunil = Employee() 
print(sunil.name, sunil.language)
print(sunil.salary)
    
print(Employee.name, Employee.language)
print(Employee.salary)


def getSalary(self):
    return self.salary