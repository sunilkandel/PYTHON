# Using walrus operator to assign values to variables in a single expression
# The walrus operator (:=) allows you to assign a value to a variable as part of an expression.
# This can be useful for reducing code duplication and improving readability.

# my_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]

# if (n := len(my_list)) > 10:

if (n := len([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11])) > 10:
    print(f"The list is too long ({n} elements but expected <= 10).")
else:
    print(f"The list is just right ({n} elements).")