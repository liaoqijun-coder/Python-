"""
概述：
    只要在函数内看到yield关键字，那么函数结束后，会返回生成器对象
yield作用：
    1.记录数据
    2. 把数据放到生成器对象中
    3. 函数执行完毕后，返回生成器对象
"""
def my_generator():
    # 思路一：列表方式实现
    # my_list=[]
    # for i in range(10):
    #     my_list.append(i)
    #
    # return my_list

    # 思路二：yield
    for i in range(10):
        yield i

if __name__ == '__main__':
    g1=my_generator()
    print(g1)
    print(type(g1))
    print(next(g1))
    print(next(g1))
    print(next(g1))
    print(next(g1))
    print("-"*22)
    for x in g1:
        print(x)