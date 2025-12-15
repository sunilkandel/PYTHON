class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __len__(self):
        return len(self.x) + len(self.y)


'''
x= [1, 2, 3] 
y= [4, 5, 6]
v = Vector(x, y)

'''
v = Vector([1, 2, 3], [4, 5, 6])    
print(len(v))  # Output: 6
print(len(v.x))  # Output: 3
print(len(v.y))  # Output: 3
