class Student:
    #演示类方法,使用
    name='小明'
    @classmethod

    def my_name(cls):
        print(f'name is {cls.name},{Student.name}，我是类方法')
    #静态方法使用
    @staticmethod
    def my_name2():
        print(f"my name2 {Student.name},我是静态方法")
if __name__ == '__main__':
    #创建学生对象
    s1=Student()
    # #通过对象调用
    s1.my_name()
    s1.my_name2()
    #通过类名调用
    Student.my_name()
    Student.my_name2()

