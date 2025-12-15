class Number:
    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        # if isinstance(other, Number):
        return Number(self.value + other.value)
        # return NotImplemented

    def __sub__(self, other):
        # if isinstance(other, Number):
        return Number(self.value - other.value)
        # return NotImplemented

    def __mul__(self, other):
        # if isinstance(other, Number):
        return Number(self.value * other.value)
        # return NotImplemented/

    def __truediv__(self, other):
    # if isinstance(other, Number):
        return Number(self.value / other.value)
    # return NotImplemented

    def __str__(self):
        return str(self.value)
    
n = Number(10)
m = Number(5)

print(n + m)
print(n - m)
print(n * m)    
print(n / m)
# print(n + 5)  # This will raise an error because 5 is not an instance of Number
# print(n - 5)  # This will raise an error because 5 is not an instance of Number
# print(n * 5)  # This will raise an error because 5 is not an instance of Number 


