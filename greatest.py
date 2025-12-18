def greatest(a,b,c):
    if (a>b and a>c ):
        print("Greatest no. is:",a)
        return a
    
    elif (b>c and b>a):
        print("Greatest no. is:",b)
        return b
    else:
        print("Greatest no. is:",c)
        return c
    
greatest(12,14,17)
greatest(60,56,8)
