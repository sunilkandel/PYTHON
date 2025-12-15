a = int(input("Enter a number: "))
b = int(input("Enter another number: "))

if b == 0:
    raise ZeroDivisionError("Division by zero is not allowed.")

elif not isinstance(a, int) or not isinstance(b, int):
    raise TypeError("Both inputs must be integers.")

else:
    print(f"The division of {a} by {b} is: {a / b}")
    
    
# The above code checks if the second number is zero before performing the division.
# If it is zero, it raises a ZeroDivisionError with a custom message.