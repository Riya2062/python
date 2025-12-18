x=int(input("enter value"))
tup=(1, 4 ,9, 16 ,25 ,36 ,49 ,64 ,81 ,100 )
i=0
while i<len(tup):
    if (tup[i]==x):
        print("Found",i)
    i+=1
    