#list multiplication in strings


n= int(input("Enter a  Number : "))
l = [str(n*i) for i in range (1, 11)]

print(l)
print("\n".join(l))