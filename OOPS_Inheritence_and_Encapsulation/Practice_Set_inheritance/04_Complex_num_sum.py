

class complex_num:
    def __init__(self, real, imaginary):
        self.real = real
        self.imaginary = imaginary

    def __add__(self, other):
        return complex_num(self.real + other.real, self.imaginary + other.imaginary)
    '''
    new_real = self.real + other.real
    new_imaginary = self.imaginary + other.imaginary
    return complex_num(new_real, new_imaginary)
    '''
    def __str__(self):
        return f"{self.real} + {self.imaginary}i"
    
    
c = complex_num(2, 3)   # Represents 2 + 3i
c1 = complex_num(4, 5)  # Represents 4 + 5i
print(c + c1)           # Adds the two complex numbers
