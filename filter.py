li=[2,3,4,5,7,8,9,10]
def even(x):
    return x%2==0

b=filter(even,li)
print(list(b))