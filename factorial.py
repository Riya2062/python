from functools import reduce
def fact(n):
    if n==1 or n==0:
        return 1    
    def mul(x,y):   
        return x*y
    return reduce(mul,range(1,n+1),1)
print(fact(3))
print(fact(5))





    
    
    