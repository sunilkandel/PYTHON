


def sum():
    try:
        a = int(input("Enter a number: "))
        b = int(input("Enter another number: "))
        add = a + b
        print(f"The sum of {a} and {b} is: {add}")
        return
    
    except ValueError :
        print(f"ValueError: Please enter a valid number.")
        return
    
    # The finally block will execute regardless of whether an exception occurs or not
    # finally will run even we return the value or not in try block and except block
    # Finally block will run no matter what happens in the code
    
    
    finally:
        print("Thank You")
        
        
sum()
        
# Finally is used in function to execute the code after try and except block
# even if the function returns a value or not.
# otherwise it is similar to print statement elsewhere in the code.
# The finally block is used to execute code that must run regardless of whether an exception occurred or not.