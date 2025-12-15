

try:
    a = int(input("Enter a number: "))
    b = int(input("Enter another number: "))
    add = a + b
    print(f"The sum of {a} and {b} is: {add}")
    
except ValueError :
    print(f"ValueError: Please enter a valid number.")
    
except ZeroDivisionError:
    print(f"ZeroDivisionError: Division by zero is not allowed.")
    
except TypeError:   
    print(f"TypeError: Please check the types of the variables.")

except NameError:
    print(f"NameError: Please check the variable names.")    
    
# except Exception as e:
#     print(f"An error occurred: {e}")
# The above code uses a try-except block to handle exceptions that may occur during the execution of the code.


print("End of the program")
# The try block contains the code that may raise an exception, and the except block contains the code that will be executed if an exception occurs.