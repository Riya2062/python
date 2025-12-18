list1=list(input("enter list element"))
list2=list1.copy()
#print(list2)
list2.reverse()
#print(list2)
if(list1==list2):
    print("its palimdrone")
else:
    print("Its not palindrome")