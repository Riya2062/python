

list1 = list(map(int, input().split()))
list2 = list(map(int, input().split()))
# 1. Use zip() to combine list1 and list2 into a list of tuples
########### Write
zipped =zip(list1,list2) 
########### Write your code above ###############
print(list(zipped))  # Converts to list for display

# 2. Use filter() with lambda function to filter out numbers greater than 2 in list1 
########### Write your code below ###############
filtered =filter(lambda list1 n,list1[n]<=2 return list1[n]) # Your code here
########### Write your code above ###############
print(list(filtered))

# 3. Using map() with lambda function to multiply each number of list1 by 2
########### Write your code below ###############
mapped =map(lambda n: n*2,list1) # Your code here
########### Write your code above ###############
print(list(mapped))from functools import reduce