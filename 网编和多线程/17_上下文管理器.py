"""
上下文管理器介绍：
    概述：
        任何一个类只要实现了__enter__()和__exit__()魔法方法，该类就是上下文管理器类，该类的对象就是上下文管理器对象。
    上下文管理器对象可以结合with使用
        格式：
        with 上下文管理器对象 as 别名：
            代码块
        特点：
            with执行前，会自动调用__enter__()方法，所以这里一般完成：初始化，创建对象的操作
            with执行前，会自动调用__exit__()方法，所以这里一般完成：初始化，释放资源的操作
    目的：
        1.with会在其内部代码结束后自动释放资源
        2.with后面只能跟上下文管理器

"""
# 需求：定义MyFile 上下文管理器类， 实现：读写文件的操作

# 1.定义类
class MyFile(object):
        #__init__方法初始化变量
    def __init__(self,file_name,file_model):
        self.file_name=file_name
        self.file_model=file_model

    # 实现enter方法，初始化，创建文件操作
    def __enter__(self):
        self.file=open(self.file_name,self.file_model,encoding='utf-8')
        # return self
        return self.file

    # 实现exit，释放文件资源操作
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.file.close()
        # 打印一个提示
        print("文件已释放")


if __name__ == '__main__':
    # with open('./1.txt','w+',encoding='utf-8') as f1:
    #     f1.write('这是普通写法')
    with MyFile("./1.txt","r+") as f:
        # f.write("这是类写法")
        data=f.read()
        print(data)
