"""
进程的特点：
    1. 进程之间是相互隔离的，线程之间的数据是相互共享的
    2.默认情况下，主线程会等待所有子进程结束再结束
    
"""
import multiprocessing
list=[]
def func1():
    for i in range(10):
        list.append(i)
        print(f"正在添加第{i}次")
    print(f"list:{list}")

def func2():
    print(f"list:{list}")


if __name__ == '__main__':
    p1 = multiprocessing.Process(target=func1)
    p2 = multiprocessing.Process(target=func2)
    p1.start()
    p2.start()