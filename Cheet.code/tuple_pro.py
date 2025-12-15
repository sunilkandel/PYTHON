# Create a tuple
my_tuple = (10, 20, 30, 40, 30, 50)

# count() - Returns the number of occurrences of an element
print(f"Count of 30: {my_tuple.count(30)}")  # Output: 2

# index() - Returns the index of the first occurrence of the specified value
print(f"Index of 40: {my_tuple.index(40)}")  # Output: 3

# len() - Returns the number of elements in the tuple
print(f"Length of tuple: {len(my_tuple)}")  # Output: 6

# min() - Returns the smallest element in the tuple
print(f"Minimum element: {min(my_tuple)}")  # Output: 10

# max() - Returns the largest element in the tuple
print(f"Maximum element: {max(my_tuple)}")  # Output: 50

# sum() - Returns the sum of the elements in the tuple
print(f"Sum of elements: {sum(my_tuple)}")  # Output: 180

# sorted() - Returns a new list containing all items in the tuple sorted
sorted_tuple = sorted(my_tuple)
print(f"Sorted tuple: {sorted_tuple}")  # Output: [10, 20, 30, 30, 40, 50]

# tuple() - Converts an iterable into a tuple (this is used to convert lists to tuples)
list_example = [60, 70, 80]
converted_tuple = tuple(list_example)
print(f"Converted tuple: {converted_tuple}")  # Output: (60, 70, 80)
