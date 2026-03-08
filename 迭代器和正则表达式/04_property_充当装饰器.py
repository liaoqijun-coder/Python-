"""
概述：
    它是关键字，表示属性的意思，可以用来实现 打方法(函数)当作变量来使用.
目的：
    简化编程

用法：
    1. 充当 装饰器使用
    2.充当 类变量使用

充当装饰器时，用法：
    1. 用@property修饰 获取值的函数。
    2. 用@property修饰 的方法名 ，来修饰设置值的函数，格式为：    @方法名.setter。
    3. 之后就可以把上述的两个函数当作属性来使用
"""

# 案例： 定义学生类， 私有化 年龄属性，提供公共的访问方式，在外界调用

class Student():
    def __init__(self):
        self.__age = 18

    # 公共接口
    @property
    def age(self):
        return self.__age
    @age.setter
    def set_age(self,age):
        self.__age =age


if __name__ == '__main__':
    #1.通过公共访问方式获取
    # s = Student()
    # print(s.get_age())
    # s.set_age(88)
    # s.get_age()
    # 2.通过property修饰
    s = Student()
    print(s.age)
    s.set_age = 55
    print(s.age)