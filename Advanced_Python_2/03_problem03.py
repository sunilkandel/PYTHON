


from functools import reduce
l = [1, 2, 4, 5, 66, 77, 4, 532, 656, 2,4, 6656, 2524, 6906]

def gretest(a,b):
    if (b>a):
        return b
    return a


greater = lambda a,b : a<b


print (reduce(gretest,l))
print (reduce(greater,l))
