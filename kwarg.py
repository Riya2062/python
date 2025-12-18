def fun(**kwargs):
    for k,val in kwargs.items():
        print(k,"=",val)

fun(s1='python', s3='23', s2='abc')
