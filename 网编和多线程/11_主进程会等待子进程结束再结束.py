"""
    默认：主进程会等待所有子进程结束在结束
 如何实现 主进程结束的时候，子进程也同步结束
    方案1：
        设置子进程为守护进程 ，特点：非飞守护进程执行结束，他的守护进程也会随之结束
    方案二：
        手动终止进程。不推荐，会导致子进程变成僵尸进程
"""
# 需求：定义一个函数，执行时间长一点，在main函数里在个代码执行时间短一点
import multiprocessing,time
def work():
    for i in range(10):
        print(f"正在工作中{i}")
        time.sleep(0.2)


if __name__ == '__main__':
    # 创建进程对象
    p1 = multiprocessing.Process(target=work,daemon=True)
    # 设置当前进程为守护进程
    # p1.daemon=True
    # 启动进程
    p1.start()
    # 拖延一下main的执行时间
    time.sleep(1)

    #手动关闭子进程
    p1.terminate()


    print("我是main，我执行结束了")

