def fun(*args):
    return sum(args)
print(fun(10,20,30))


def multiply(*args):
    result=1
    for num in args:
        result*=num
    return result


print(multiply(5,2,3))