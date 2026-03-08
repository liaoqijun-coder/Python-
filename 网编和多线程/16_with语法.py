"""
    语法：
        with open('路径','模式','码表') as 别名
            代码
    特点：
        在with语句结束后，是自动释放资源
    原理：
        with后面只能跟上下文管理器
"""
f=open("./1.txt","r",encoding='utf-8')
data=f.read()
print(data)
