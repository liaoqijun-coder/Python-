class Master:
    def __init__(self):
        self.gongfu=['古法煎饼配方']
    def make_cake(self):
        print(f'采用{self.gongfu}制作')
class School:
    def __init__(self):
        self.gongfu=['黑马ai配方']
    def make_cake(self):
        print(f'采用{self.gongfu}制作')
class Student(Master, School):
    def __init__(self):
        self.gongfu=['自研配方']
    def make_cake(self):
        print(f'采用{self.gongfu}制作')
    def master_cake(self):
        Master.__init__(self)
        Master.make_cake(self)
    def school_cake(self):
        School.__init__(self)
        School.make_cake(self)

if __name__ == '__main__':
    s = Student()
    # print(s.gongfu)
    s.make_cake()
    s.master_cake()
    s.school_cake()

