# Creating a list








my_list = [10, 20, 30, 40, 30]








# append() – adds element at the end
my_list.append(50)
print(my_list)  # [10, 20, 30, 40, 30, 50]

# extend() – adds multiple elements
my_list.extend([60, 70])
print(my_list)  # [10, 20, 30, 40, 30, 50, 60, 70]

# insert() – insert at specific position
my_list.insert(2, 25)
print(my_list)  # [10, 20, 25, 30, 40, 30, 50, 60, 70]

# remove() – remove first occurrence of value
my_list.remove(30)
print(my_list)  # [10, 20, 25, 40, 30, 50, 60, 70]

# pop() – remove and return last item (or at index)
my_list.pop()
print(my_list)  # [10, 20, 25, 40, 30, 50, 60]

my_list.pop(1)
print(my_list)  # [10, 25, 40, 30, 50, 60]

# index() – find index of first occurrence
print(my_list.index(30))  # 3

# count() – count how many times an item appears
print(my_list.count(30))  # 1

# sort() – sort in ascending order
my_list.sort()
print(my_list)  # [10, 25, 30, 40, 50, 60]

# reverse() – reverse the list
my_list.reverse()
print(my_list)  # [60, 50, 40, 30, 25, 10]

# copy() – copy list to new variable
new_list = my_list.copy()
print(new_list)  # [60, 50, 40, 30, 25, 10]

# clear() – remove all elements
new_list.clear()
print(new_list)  # []

# -------------------------------
# Common List Functions

# len() – number of elements
print(len(my_list))  # 6

# max() – maximum value
print(max(my_list))  # 60

# min() – minimum value
print(min(my_list))  # 10

# sum() – sum of elements
print(sum(my_list))  # 215

# sorted() – returns a new sorted list
print(sorted(my_list))          # [10, 25, 30, 40, 50, 60]
print(sorted(my_list, reverse=True))  # [60, 50, 40, 30, 25, 10]

# list() – convert something to a list
print(list("Hello"))  # ['H', 'e', 'l', 'l', 'o']
