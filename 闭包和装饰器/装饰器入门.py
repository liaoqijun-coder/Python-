"""
装饰器：在不改变原函数代码的条件下，为函数增加功能
要求：
1.有嵌套 2.有返回 3.有引用 4.有增加功能
格式：def func_out(形参):
        ....
        def func_inner(形参):
            ....
            对外部函数变量的引用
            有额外功能
        return func_inner
装饰器用法：
    方法一：
        变量名=装饰器名(要被修饰的函数名)
        变量名     # 相当于在调用被装饰后的函数
    方法二：
        在定义函数的上方＋@装饰器名，在直接调用函数即可
"""



# 需求：在已有函数功能上，增加在评论上方输出登陆后即可发布评论


def func_out(fn):
    def inner():
        print("你已经成功登录")
        fn()
    return inner
@func_out
def comment():
    print("可以发布评论了")

# 演示方式一：
# comment=func_out(comment)
# comment()
#演示方式二：

comment()
