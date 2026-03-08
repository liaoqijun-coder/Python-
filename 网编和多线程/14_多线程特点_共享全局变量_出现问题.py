"""
案例:
    演示线程环境, 操作共享变量, 引发安全问题.
需求:
    定义两个函数, 实现循环100W次, 每循环一次给全局变量加1, 创建两个子线程, 关联两个函数, 查看结果.

发现问题, 程序值出现了非法值的情况:
    问题描述: 多线程并发, 操作共享变量, 引发安全问题, 即: 非法值问题.
    产生原因:
        正常情况:
            1. 当 g_num的值为1的时候, 此时 t1线程抢走资源, 执行了一次累加, 然后 g_num = 0  ->  g_num = 1
            2. 然后 t2线程抢走资源, 执行一次累加, 然后: g_num = 1  ->  g_num = 2
            3. 这个是正常情况, 累加2次, g_num的值 增量了 2.
        非法情况:
            1. 当 g_num的值为 1 的时候, 此时t1先抢到资源, 然后读取 g_num的值 为 1
            2. 当t1线程还没有来得及对 g_num变量值做 + 1操作时, 被 t2线程抢走了资源, 此时 t2线程读到的 g_num的值依旧1
            3. 此时就会出现安全问题, 即: 累加了 2 次, 但是 g_num的值只增加了 1.
                t1线程: g_num = 0 -> g_num = 1
                t2线程: g_num = 0 -> g_num = 1
        解决方案：
            采用 加锁的 思想解决.
"""

# 导包
import threading

# 1. 定义全局变量
g_num = 0       # global number: 全局变量.'


# 2. 定义函数, 对 全局变量, 累加 100W次.
def method1():
    for i in range(1000000):
        # 声明是全局变量.
        global g_num
        # 变量值累加1
        g_num += 1
    print(f'method1函数, g_num: {g_num}')

# 3. 定义函数, 对 全局变量, 累加 100W次.
def method2():
    for i in range(1000000):
        # 声明是全局变量.
        global g_num
        # 变量值累加1
        g_num += 1
    print(f'method2函数, g_num: {g_num}')

# 4. 在main函数中测试.
if __name__ == '__main__':
    # 4.1 创建子线程, 关联函数.
    t1 = threading.Thread(target=method1)
    t2 = threading.Thread(target=method2)

    # 4.2 开启线程.
    t1.start()
    t2.start()