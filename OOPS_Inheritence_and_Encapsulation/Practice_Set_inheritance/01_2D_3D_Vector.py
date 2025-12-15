''' Create a class called Vector2D and use it to create another class representing a Vector3D.'''

class Vector2D:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        
    def self(self):
        print(f"Vector2D: {self.x}x + {self.y}y")
        
        
class Vector3D(Vector2D):
    # Inheriting from Vector2D class
    def __init__(self, x, y, z):
        super().__init__( x, y)
        self.z = z
    def self(self):
        print(f"Vector3D: {self.x}x + {self.y}y + {self.z}z")
    
a = Vector2D(1, 2)
b = Vector3D(6, 7, 9)

a.self()
b.self()