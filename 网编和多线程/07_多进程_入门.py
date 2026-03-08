"""
多进程介绍:
    概述:
        它是多任务的一种表现形式, 用于实现多个任务同时执行的, 可以充分利用CPU资源, 提高程序效率.
        进程是CPU分配资源的最小单位.
    大白话解释:
        1个软件(可执行程序, 例如: .exe) 就是1个 进程, 进程内部可以有多个线程.

    实现步骤:
        1. 导包.
            import multiprocessing
        2. 创建进程对象.
            p1 = multiprocessing.Process(target=目标函数名)
        3. 启动进程.
            p1.start()
"""
# 导包
import multiprocessing,time

# 需求: 使用多进程模拟一边写代码, 一边听音乐.

# 1. 定义函数, 表示: 敲代码.
def coding():
    for i in range(10):
        time.sleep(0.01)
        print("正在敲代码")

# 2. 定义函数, 表示: 听音乐
def music():
    for i in range(10):
        time.sleep(0.01)
        print("正在听音乐")


# 3. 在main函数中调用.
if __name__ == '__main__':
    # 3.1 如下是单进程程序, 即: 前边的内容不执行结束, 后边的代码, 无法执行.
     # coding()
     # music()

    # 3.2 要想让上述的两个函数(多任务)同时执行(并行), 可以用: 多进程的方式来实现, 即: 1个进程管理1个任务即可.
    # 创建2个进程对象, 分别关联上述的两个函数.
    p1 = multiprocessing.Process(target=coding)
    p2 = multiprocessing.Process(target=music)

    # 3.3 启动进程即可, 它们会 "抢资源", 即: 谁抢到, 谁执行.
    p1.start()
    p2.start()
    # 3.4 加入main进程
    for i in range(1, 11):
        print(f'main...{i}')
        time.sleep(0.01)
