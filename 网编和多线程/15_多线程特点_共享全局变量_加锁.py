"""
概述：
    多线程并发，操作同一数据，可能引发安全问题，使用加锁解决

步骤：
    1.创建锁。
    2.在合适的地方使用锁
    3.再合适的地方释放锁
细节：
    1.必须要使用同一把锁，否则会出现锁不住的情况
    2.必须在合适的时机释放锁，否则会出现死锁的情况
"""
import threading

# 1.定义全局变量，创建锁
g_num = 0
my_lock = threading.Lock()


# 2.定义函数，对全局变量累加一百万次
def method1():
    # 加锁
    my_lock.acquire()
    for i in range(1000000):
        global g_num
        g_num += 1

    print(f"method1累加完成：{g_num}")
    my_lock.release()

def method2():
    my_lock.acquire()
    for i in range(1000000):
        global g_num
        g_num += 1
    print(f"method2累加完成：{g_num}")
    my_lock.release()
if __name__ == '__main__':
    t1 = threading.Thread(target=method1)
    t2 = threading.Thread(target=method2)
    t1.start()
    t2.start()