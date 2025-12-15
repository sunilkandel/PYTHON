# Create a dictionary
my_dict = {
    'name': 'Alice',
    'age': 25,
    'city': 'New York'
}

# 1. clear() - Clears all the items in the dictionary
my_dict.clear()
print("After clear:", my_dict)  # Output: {}

# Recreate the dictionary
my_dict = {
    'name': 'Alice',
    'age': 25,
    'city': 'New York'
}

# 2. copy() - Returns a shallow copy of the dictionary
dict_copy = my_dict.copy()
print("Copy of dictionary:", dict_copy)  # Output: {'name': 'Alice', 'age': 25, 'city': 'New York'}

# 3. fromkeys() - Returns a new dictionary with keys from an iterable and values set to a specified value
new_dict = {}.fromkeys(['a', 'b', 'c'], 0)
print("New dictionary from keys:", new_dict)  # Output: {'a': 0, 'b': 0, 'c': 0}

# 4. get() - Returns the value for the given key, or a default if the key doesn't exist
value = my_dict.get('age', 'Not Found')
print("Get value for 'age':", value)  # Output: 25

# 5. items() - Returns a view object with key-value pairs as tuples
items = my_dict.items()
print("Items in dictionary:", items)  # Output: dict_items([('name', 'Alice'), ('age', 25), ('city', 'New York')])

# 6. keys() - Returns a view object with the keys of the dictionary
keys = my_dict.keys()
print("Keys in dictionary:", keys)  # Output: dict_keys(['name', 'age', 'city'])

# 7. pop() - Removes and returns the value for a given key
removed_value = my_dict.pop('age')
print("Removed value for 'age':", removed_value)  # Output: 25
print("Dictionary after pop:", my_dict)  # Output: {'name': 'Alice', 'city': 'New York'}

# 8. popitem() - Removes and returns a random (key, value) pair
random_item = my_dict.popitem()
print("Random item popped:", random_item)  # Output: ('city', 'New York') (random pair)
print("Dictionary after popitem:", my_dict)  # Output: {'name': 'Alice'}

# 9. setdefault() - Returns the value if the key exists, else sets the key with the default value
default_value = my_dict.setdefault('age', 30)
print("Set default value for 'age':", default_value)  # Output: 30
print("Dictionary after setdefault:", my_dict)  # Output: {'name': 'Alice', 'age': 30}

# 10. update() - Updates the dictionary with items from another dictionary or iterable
my_dict.update({'city': 'Boston', 'gender': 'Female'})
print("Dictionary after update:", my_dict)  # Output: {'name': 'Alice', 'age': 30, 'city': 'Boston', 'gender': 'Female'}

# 11. values() - Returns a view object with all the values in the dictionary
values = my_dict.values()
print("Values in dictionary:", values)  # Output: dict_values(['Alice', 30, 'Boston', 'Female'])
