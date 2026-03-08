# 导包
import threading

# 需求：创建全局变量列表形式，定义两个函数，1个添加数据，1个读取数据，查看线程之间数据是否共享
import time,threading
my_list=[]

def write():
    for i in range(1,10):
        time.sleep(0.3)
        my_list.append(i)
        print(f"写入数据{i}")
    print(f"write函数:{my_list}")

def read():
    time.sleep(0.8)
    print(f"read函数：:{my_list}")


if __name__ == '__main__':
    t1 = threading.Thread(target=write)
    t2 = threading.Thread(target=read)
    t1.start()
    t2.start()
