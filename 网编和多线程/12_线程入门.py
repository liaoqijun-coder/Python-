"""
    线程的实现步骤：
        1.导包
        2.创建线程对象
        3.启动线程
    结论：
    1. 进程是CPU分配资源的基本单位，线程是CPU调度资源的基本单位
    2.多进程和多线程的执行具有随机性，是因为：CPU在做着高效的切换
    3.操作系统分配资源的时候，有两种调度方式：
        均分时间片
        抢占式调度：谁抢到，谁执行

    带参数的线程：
        和进程的参数一致
            target: 关联目标函数
            name: 线程名字
            args:元组形式传参
            kwargs:字典形式传参
        线程的默认命名规则：thread-n(关联函数名)


    多线程的特点：
    1.多线程的执行具有随机性
    2.默认情况下，主线程会等待所有的子线程结束再结束   #记忆： 可以使用守护线程的方式解决。
    3.线程之间数据是共享的
    4.线程之间数据共享可能引发安全问题，需要通过互斥锁来解决
"""
import threading, time
# 需求：多线程模拟，一边写代码一边听音乐
def coding(name,num):
    for i in range(1,num+1):
        time.sleep(0.1)
        print(f"{name}正在写第{i}行代码")

def music(name,num):
    for i in range(1,10):
        time.sleep(0.1)
        print(f"{name}正在听第{i}首音乐")



if __name__ == '__main__':
    t1 = threading.Thread(target=coding, args=("钟离", 10),daemon=True)
    print(f"t1的线程名：{t1.name}")
    t2 = threading.Thread(target=music, kwargs={"name": "云霄", "num": 10},daemon=True)
    print(f"t2<UNK>{t2.name}")
    print(f"t2的线程名：{t2.name}")
    t1.start()
    t2.start()
    time.sleep(0.5)
    print("main函数结束了")