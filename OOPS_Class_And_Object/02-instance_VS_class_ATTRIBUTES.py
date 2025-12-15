class Employee:
    #Class attributes
    name= "Sunil"
    language = "py"
    salary = 10000000
    
sunil = Employee() 
sunil.language = "Js" #instance attributes is first priority compared to class
print(sunil.name, sunil.language)
print(sunil.salary)
    