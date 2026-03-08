class Master(object):
    def __init__(self):
        self.gongfu=['古法秘方']
    def __make_cake(self):
        print(f'使用{self.gongfu}制作')
    def old_make_cake(self,passwd):
        if passwd ==666:
            self.__make_cake()
        else:
            print('密码错误')
if __name__ == '__main__':
    m = Master()
    print(m.gongfu)
    m.old_make_cake(9)