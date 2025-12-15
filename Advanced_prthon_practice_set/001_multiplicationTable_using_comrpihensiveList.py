n = int(input("Enter a number: "))
# Using list comprehension

multiplication_table = [f"{n} x {i} = {n * i}" for i in range(1, 11)]
#Printing the multiplication table using list comprehension.
# print("\n"multiplication_table) #Printing the multiplication table using list comprehension.


# Using join to avoid printing list in one line and to print each element in new line as string.
print("\n".join(multiplication_table))   #Using join to avoid printing list in one line and to print each element in new line as string

with open ("Table.txt", "a") as f:
    f.write(f"Table of {n}: \n")
    f.write("\n".join(multiplication_table) + "\n\n\n")
    
    

print("Hello world")