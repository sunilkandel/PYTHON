l = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# Using list comprehension to create a new list with squares of every numbers


squaredList = [x**2 for x in l]
print(squaredList)


#same as


# squaredList = []
# for x in l:
#     squaredList.append(x**2)
    
# print(squaredList)
# # Output: [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]