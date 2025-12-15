class Employee:
    salary = 20000
    increment = 20  # 20% increment
    
    @property
    def salaryAfterIncrement(self):
        
        #It will return the salary after increment (Salary incerase by 20%)
        self.newsalary = self.salary + (self.salary * self.increment) / 100
        return self.newsalary
    
    @salaryAfterIncrement.setter
    def salaryAfterIncrement(self, newsalary):
      self.increment = ((newsalary - self.salary) / self.salary) * 100
      
    
e = Employee()
print(f"Your old salary is {e.salary}")
# e.salaryAfterIncrement = e.salaryAfterIncrement
# print(e.salaryAfterIncrement)
print(f"Salary incremented by {e.increment}%")
print(f"The salary is increased by {e.increment}% and the new salary is {e.salaryAfterIncrement}")
print(e.newsalary)