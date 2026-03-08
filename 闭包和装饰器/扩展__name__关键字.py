# 需求：要求定义一个既可以装饰减法又可以装饰加法的装饰器，即带有参数的装饰器


# 1.定义装饰器

def fun_outer(fn_obj):
    def inner(a,b):
        if fn_obj.__name__ == "substract":
            print("正在计算减法中")
        elif fn_obj.__name__ == "add":
            print("正在计算加法中")
        return fn_obj(a,b)
    return inner
# 2.定义原函数

@fun_outer
def add(a,b):
    sum = a+b
    return sum
@fun_outer
def substract(a,b):
    sum = a-b
    return sum

print(add(1,2))
print(substract(1,2))