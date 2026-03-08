"""
# 案例：
    带参数的进程, 即：target，args,kwargs,name
        target: 关联目标函数的，即： 当前进程要执行的函数.
        args:以元组的形式给进程传参，要求：个数，顺序要一致。
        kwargs:以字典的形给进程传参，要求：字典中的key的名称要和目标函数的参数名称保持一致，无顺序要求
        name:进程的名字，默认是：Process-n,n是从一开始
"""
# 要求： 编写多进程代码，某人在写代码，某人在听音乐
import multiprocessing
import time


def coding(name,num):
    for i in range(1,num):
        print(f"{name}正在写第{i}行代码.....")
        time.sleep(0.1)

# 2. 定义函数，某人正在听音乐
def music(name,num):
    for i in range(1,num):
        print(f"{name}正在听第{i}首音乐.....")
        time.sleep(0.1)

if __name__ == '__main__':
    p1=multiprocessing.Process(target=coding,args=('李四',10),name="我是p1")
    p2=multiprocessing.Process(target=music,kwargs={'num':10,'name':'虚竹'},name="<UNK>p2")
    p1.start()
    p2.start()
    print(p1.name)
    print(p2.name)
print("我执行了几次")