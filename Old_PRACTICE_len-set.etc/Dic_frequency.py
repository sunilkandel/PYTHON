# element = int(input("Enter the element of the list seperated by space: ").split())

elements = input("Enter the element of the list seperated by space: ").split()

frequency= {}

for element in elements:
    if element in frequency:
        frequency [element] += 1
    else:
        frequency [element]= 1
print("\n   Frequency of each element ")
print (frequency)
