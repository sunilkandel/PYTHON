class Demo:
    a = 4
    
o = Demo()
print(o.a) #print the class attributes because instance attributes is not present


o.a = 0
print(o.a) #print the instance attributes because instance attributes is  present


print(Demo.a) #Print the class attribute

# Class attributs will never change always even instance attribute are present