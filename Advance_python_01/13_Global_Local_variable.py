

# Global and Local Variables
# Global variables are defined outside of any function and can be accessed anywhere in the code.
# Local variables are defined within a function and can only be accessed within that function.


#Global variable
# This variable can be accessed anywhere in the code
a = 44

def my_function():
    # Local variable
    # This variable can only be accessed within this function
    b = 22
    a = 55  # This creates a new local variable 'a' within the function scope
    print("Inside the function, a =", a)  # Accessing global variable
    print("Inside the function, b =", b)  # Accessing local variable
    # return a + b  # This will raise an error if b is not defined in the global scope
    
print("Before calling the function, a =", a)  # Accessing global variable
my_function()  # Calling the function
print("After calling the function, a =", a)  # Accessing global variable
print(a)