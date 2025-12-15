
''' Without the walrus operator'''

value = input("Enter something: ")
if len(value) > 5:
    print("Long input!")


# The above code checks if the length of the input value is greater than 5 and prints a message if it is.
# However, it requires two lines of code: one for getting the input and another for checking the length.
# This can be less efficient and less readable, especially if you need to use the input value multiple times.
# The walrus operator allows you to combine these two steps into one, making the code cleaner and more efficient.




'''
OR

'''



''' With the walrus operator '''

# The above code can be rewritten using the walrus operator as follows:
# The walrus operator (:=) allows you to assign a value to a variable as part of an expression.

if (value := input("Enter something: ")) and len(value) >= 5:
    print("Long input!")
    
else:
    print("Value length is less than 5")

# The above code can be rewritten using the walrus operator as follows:
# The walrus operator (:=) allows you to assign a value to a variable as part of an expression.
# The walrus operator allows you to assign the input value to the variable `value` and check its length in a single line.
# This can make the code more concise and readable, especially when dealing with multiple conditions or assignments.