class Number:
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c 

    def __add__(self, other):

        return Number(self.a + other.a, self.b + other.b, self.c + other.c)


    def __sub__(self, other):

        return Number(self.a- other.a, self.b- other.b, self.c- other.c)


    def __mul__(self, other):
        return self.a * other.a + self.b * other.b + self.c * other.c
        # return Number(self.a * other.a + self.b * other.b + self.c * other.c)



    def __str__(self):
        return f"{self.a}i  + {self.b}j  + {self.c}k"  #multiply function is not working here"
    

    
a = Number(1, 2, 3)
b = Number(4, 5, 6) 
c = Number(7, 8, 9)


print(a + b)
print(a-b)
print(a * b)  # multiply and then add the values
print(a * c)


print(a + b + c)
print(a-b-c)
# print(a * b * c)