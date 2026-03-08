"""
记忆：
    1.在操作系统中每个进程都有独立自己的进程号，且是唯一的
    2. 好处在于我们可以锁定唯一的进程，方便我们管理
    3. 进程号是可以重复使用的，当进程关闭时，操作系统会收回进程号
    4.知道进程号，方便我们查找进程之间的关系，例如：当前进程是由哪个父进程创建出来的
如何知道进程号：
      方式一：osm模块的getpid()函数
      方式二：multiprocessing.Process().pid 属性

如何获取当前进程的父进程：
    os模块的 getppid()函数。

单词解释：
    os:operating system
    pid :process id
    ppid :parent process pid
"""
import multiprocessing,time,os

def coding(name,num):
    print(f"p1进程id{os.getpid()},{multiprocessing.current_process().pid},父进程：{os.getppid()}")
    for i in range(1,num):
        print(f"{name}正在写第{i}行代码.....")
        time.sleep(0.1)

# 2. 定义函数，某人正在听音乐
def music(name,num):
    print(f"p2进程id{os.getpid()},{multiprocessing.current_process().pid},父进程：{os.getppid()}")
    for i in range(1,num):
        print(f"{name}正在听第{i}首音乐.....")
        time.sleep(0.1)

if __name__ == '__main__':
    p1=multiprocessing.Process(target=coding,args=('李四',10),name="我是p1")
    p2=multiprocessing.Process(target=music,kwargs={'num':10,'name':'虚竹'},name="<UNK>p2")
    p1.start()
    p2.start()
    print(f"main函数的进程ID{os.getpid()},{multiprocessing.current_process().pid},父进程id:{os.getppid()}")
    print(p1.name)
    print(p2.name)


