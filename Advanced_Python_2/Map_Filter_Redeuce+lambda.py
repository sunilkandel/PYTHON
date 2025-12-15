from functools import reduce


#Map Example

l = [3, 6, 7, 8, 5, 2, 10, 14, 13, 28]

print (f"Main list : {l} \n")
square = lambda l: l*l
sqList = map(square, l)
print(f"Squared List : {list(sqList)}")




#Filter example

def even(n):
    if (n%2 == 0):
        return True
    return False

even2 = lambda n : n%2 ==0  # LAMBDA 

onlyEven = filter (even, l)
onlyEven2 = filter (even2, l)

print(f"Only even numbers : {list(onlyEven)}")    
print(f"Only even numbers : {list(onlyEven2)}")    




#reduce example

def sum(a,b):
    return a+b

#       OR

sum2 = lambda a,b : a+b  #LAMBDA


print(f"Sum of all num : {reduce(sum, l)}")
print(f"Sum of all num : {reduce(sum2, l)}")
