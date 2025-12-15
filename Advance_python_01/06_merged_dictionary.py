dict1 = {'a': 1, 'b': 2}
dict2 = {'d': 3, 'c': 4}


''' Merging dictionaries using different methods'''
# 1. Using the `|` operator (Python 3.9+)
merged_dict1 = dict1 | dict2

# 2. Using the `update()` method

merged_dict2 = {**dict1, **dict2}


print(merged_dict1)  
print(merged_dict2)  