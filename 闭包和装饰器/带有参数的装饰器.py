# 需求：要求定义一个既可以装饰减法又可以装饰加法的装饰器，即带有参数的装饰器


# 1.定义装饰器
def logging(flag):
    def fun_outer(fn_obj):
        def inner(a,b):
            if flag=="+":
                print("计算加法中")
            elif flag=="-":
                print("计算减法中")
            return fn_obj(a,b)
        return inner
    return fun_outer
# 2.定义原函数

@logging("+")
def add(a,b):
    sum = a+b
    return sum
@logging("-")
def substract(a,b):
    sum = a-b
    return sum

print(add(1,2))
print(substract(1,2))