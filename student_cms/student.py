#定义学生类储存学生信息，用于初始化学生信息
class Student(object):
    def __init__(self,name,gender,age,mobile,des):
        self.name=name
        self.gender=gender
        self.age=age
        self.mobile=mobile
        self.des=des
    #重构str方法，输出对象时输出字符串
    def __str__(self):
        return f'姓名：{self.name},性别：{self.gender},年龄：{self.age},电话：{self.mobile},描述信息：{self.des}'



#在main函数中测试
if __name__ == '__main__':
    #创建学生类对象
    st1=Student('熊大','男','19','1244343434','喜欢翠花')
    #打印学生类对象
    print(st1,type(st1))

