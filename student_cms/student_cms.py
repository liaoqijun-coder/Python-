#完成具体业务的实现
from student import Student
#定义学生管理系统类
class StudentCms:
    def __init__(self):
        self.stu_list = []
    #show_view()  打印页面菜单
    def show_view(self):
        print('*'*39)
        print('本学生管理系统有以下功能')
        print("\t1.添加学生信息")
        print('\t2.删除学生信息')
        print('\t3.修改学生信息')
        print('\t4.查看单个学生信息')
        print('\t5.查看所有学生信息')
        print('\t6.保存学生信息')
        print('\t0.退出系统')
        print('*'*39)
    #add_student()   添加学生信息
    def add_student(self):
        #对姓名设置唯一，避免二次录入
        name = input('请录入学生姓名：')
        for stu in self.stu_list:
            if name==stu.name:
                print('系统已存在该学生')
                return
        gender=input('请录入性别；')
        age=int(input('请录入年龄；'))
        mobile=input('请录入电话号码；')
        des=input('请录入描述信息；')
        #将信息封装成学生对象
        st=Student(name,gender,age,mobile,des)
        #把学生对象封装到学生列表中
        self.stu_list.append(st)
        print(f"你已成功录入{st.name}\n")
    #del_student()  删除学生信息
    def del_student(self):
        del_student=input('请输入你要删除的学生的姓名：')
        #从对象列表中取出学生对象，将学生对象的name属性和录入的对比
        for stu in self.stu_list:
            if stu.name==del_student:
                self.stu_list.remove(stu)
                print(f'你已经成功删除{del_student}')
                print()

        else:
            print(f'你要删除的{del_student}学生信息不存在')
            print()
    #update_student ()  修改学生信息
    def update_student(self):
        upd_student=input('请输入你要修改的学生的姓名：')
        #从对象列表中取出学生对象，将学生对象的name属性和录入的对比
        for stu in self.stu_list:
            if stu.name==upd_student:
                #走这里说明当前的stu是我们要修改的
                stu.gender=input('请输入要修改的学生性别')
                stu.age=int(input('请输入要修改的学生年龄'))
                stu.mobile=input('请输入要修改的学生电话')
                stu.des=input('请输入要修改的学生描述信息')
                print(f'你已经成功修改{upd_student}的信息')
            else:
                print('你要修改的学生信息不存在')
                print()
    #search_student()  查看单个学生信息
    def search_student(self):
        search_student=input('请输入你要查询的学生姓名：')
        for stu in self.stu_list:
            if stu.name==search_student:
                print(f"学生{stu.name}已找到信息如下：")
                print(stu,end='\n\n')
                return
        else:
            print(f'你要查询的学生{search_student}不存在')
    #search_all()  查看所有学生信息
    def search_all(self):
        #判断列表内是否有学生信息
        if len(self.stu_list)==0:
            print("暂无学生信息，请录入后查看。\n")
        else:
            for stu in self.stu_list:
                print(stu)
            print()
    #save_student()  保存学生信息
    def save_student(self):
        #关联目的地文件，用于将学生信息写入到文件中
        with open('student.txt','w',encoding='utf-8') as f:
            st_list=[stu.__dict__ for stu in self.stu_list]
            f.write(str(st_list))

    #load_student()  从文件中加载学生信息 ->读档
    def load_student(self):
        try:
            with open(r'student.txt','r',encoding='utf-8') as dest_f:
                data_list=dest_f.read()
                #判断文件是否有内容
                if len(data_list)<=0:
                    data_list=[]
                #走到这里说明文件有内容,将为字符串的内容转化为列表
                data_dict=eval(data_list)
                self.stu_list=[Student(**stu_dict)for stu_dict in data_dict]
        except:
            dest_f=open('student.txt','w',encoding='utf-8')
            dest_f.close()


    #start()        程序的入口函数，用于接收用户的输入，完成功能的调用
    def start(self):
        self.load_student()
        #定义while循环不断执行
        while True:
            #调用show_view打印功能菜单
            self.show_view()
            #提示用户要操作的功能，并接收
            input_num=input('请输入你要操作的功能编号:\n')
            if input_num == '1':
                # print("\t1.添加学生信息")
                self.add_student()
            elif input_num == '2':
                # print('\t2删除学生信息')
                self.del_student()
            elif input_num == '3':
                # print('\t3修改学生信息')
                self.update_student()
            elif input_num == '4':
                # print('\t4查看单个学生信息')
                self.search_student()
            elif input_num == '5':
                # print('\t5查看所有学生信息')
                self.search_all()
            elif input_num == '6':
                # print('\t6保存学生信息')
                self.save_student()
            elif input_num == '0':
                quit_num=input('你真的要退出系统吗（Y/N）')
                if quit_num.upper() == 'Y':
                    #退出系统时自动保存
                    self.save_student()
                    print('期待下次再见')
                    break
            else:
                print('\t暂时没有该功能')

if __name__ == '__main__':
    st_cms=StudentCms()
    st_cms.show_view()
    st_cms.load_student()
