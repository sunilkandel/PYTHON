'''
Try Except Else is used to handle exceptions in Python.
The else block is executed if the try block does not raise an exception.

'''


try:
    a = int(input("Enter a number: "))
    b = int(input("Enter another number: "))
    add = a + b
    print(f"The sum of {a} and {b} is: {add}")
    
except ValueError :
    print(f"ValueError: Please enter a valid number.")
    

#else statement will execute after the try block if no exception occurs
else:
    print("Thank You")