# 闭包的要求：1.有嵌套 2.有返回 3，有引用
def func_outer(num1):

    def inner(num2):

        sum=num1+num2
        #有引用 内部函数访问外部函数的变量

        print(f"sum的值是{sum}")
    return inner            # 有返回 吧内部函数对象 当作返回值放回
my_fun=func_outer(5)
print(my_fun)
my_fun(6)