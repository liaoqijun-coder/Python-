# 需求：定义一个可以计算多个数据之和，和字典value之和的函数，在不改变源代码的基础上，加上额外功能：正在努力计算中。

def fun_outer(fn_name):
    def inner(*args, **kwargs):
        print("正在努力计算中.....")
        return fn_name(*args, **kwargs)

    return inner

@fun_outer
def sum(*args,**kwargs):
    result=0
    for arg in args:
        result += arg
    for kwarg in kwargs.values():
        result += kwarg
    return result
print(sum(1,2,3,a=4,b=5,c=6))



