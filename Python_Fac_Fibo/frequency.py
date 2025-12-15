element = input ("Enter the element of the list separated by space : ").split()

frequency ={}
for element in element:
    if element in frequency:
        frequency [element] +=1
    else:
        frequency [element] =1
print("\n Frequency of each element.")
print(frequency)