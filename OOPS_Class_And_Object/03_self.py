class Employee:
    name= "Sunil"
    language = "py"
    salary = 10000000
    
    
    def getinfo(self):
        print(f"The language is {self.language}. The salary is {self.salary}")

    def greet(self):
        print(f"Hello {self.name},{self.salary}")


r = Employee()
sunil = Employee() 
sunil.language = "Js" #instance attributes is first priority compared to class
# print(sunil.name, sunil.language)
# Employee.getinfo(sunil)
sunil.getinfo()
r.getinfo()
Employee.greet(sunil)
