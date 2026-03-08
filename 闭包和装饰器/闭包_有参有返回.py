"""
记忆：装饰器内部的函数，必须要和被装饰的函数格式保持一致
"""
# 需求：在有参有返回的函数基础上加上友情提示
# 1.定义装饰器
def func_outer(fn_name):
    def func_inner(a,b):   # 有嵌套
        print("正在计算加载中...") #有新的功能
        return fn_name(a,b)   #有引用
    return func_inner # 有返回
# 2.定义原函数
@func_outer
def get_sum(a,b):

    sum=a+b
    return sum


#基础写法：
# get_sum=func_outer(get_sum)
# print(get_sum())

print("-"*22)

# # 语法糖写法
print(get_sum(22,88))