"""
什么是链表（单向）：链表由元素域（数值域）+链接域（地址域）组成，前面节点的地址域指向后一个节点的地址，
最后一个节点的地址域为空none
"""

#定义节点类
class Singlenode(object):
    def __init__(self,item):
        self.item=item
        self.next=None
#定义链表类
class Singlelinkedlist():
    def __init__(self,head=None):
        self.head=head
    #判断链表是否为空的方法
    def is_empty(self):
        return self.head==None
    #判断链表的长度
    def length(self):
        cur=self.head
        length=0
        while cur is not None:
            length+=1
            cur=cur.next
        return length
    #遍历链表
    def traver(self):
        cur=self.head
        while cur is not None:
            print(cur.item)
            cur=cur.next
    #链表头部添加元素、
    def add(self,item):
        new_node=Singlenode(item)
        new_node.next=self.head
        self.head=new_node
    #链表尾部添加元素
    def append(self,item):
        new_node = Singlenode(item)
        if self.is_empty():
            self.head=new_node
        else:
            cur=self.head
            while cur.next is not None:
                cur=cur.next
            cur.next=new_node
    #链表在指定位置插入元素
    def insert(self,pos,item):
        #如果插入位置不存在（超出最大索引时）
        if pos<0:
            self.add(item)
        #如果超过最大时
        elif pos>self.length():
            self.append(item)
        #运行到这里是正常情况
        else:
            count=0
            cur=self.head
            while count < pos - 1:
                count += 1
                cur = cur.next
            new_node = Singlenode(item)
            new_node.next=cur.next
            cur.next=new_node
    #链表查找元素
    def search(self,item):
        cur=self.head
        while cur is not None:
            if cur.item==item:
                return True
            cur=cur.next
        return False
    def remove(self,item):
        cur=self.head
        pre=None
        while cur is not None:
            if cur.item==item:
                if cur==self.head:
                    self.head=cur.next
                else:
                    pre.next=cur.next
                break

            else:
                pre = cur
                cur = cur.next





if __name__ == '__main__':
    #测试节点类
    #打印节点对象
    # node1=Singlenode("小明")
    # print(node1)
    # print(node1.item)
    # print(node1.next)
    # print('----'*10)
    # #打印链表对象
    my_ll=Singlelinkedlist()
    # print(my_ll)
    # print(my_ll.head)
    # print(my_ll.head.next)
    # print(my_ll.head.item)
    # print("----"*10)
    #判断链表是否为空：
    print(my_ll.is_empty())
    print("----" * 10)
    #链表的长度
    print(f"链表的长度为{my_ll.length()}")
    print("----" * 10)
    #遍历链表
    my_ll.traver()
    print("----" * 10)
    #在链表头部添加元素
    # my_ll.add("小美")
    #在链表尾部添加元素
    my_ll.append("a")
    my_ll.append("b")
    my_ll.append("c")
    my_ll.traver()
    print("----" * 10)
    #插入元素
    my_ll.insert(-1,"d")
    my_ll.traver()
    print("----" * 10)
    #查找元素

    print(my_ll.search("a"))
    print("----" * 10)
    #删除指定元素
    my_ll.traver()

    my_ll.remove("a")
    print("----" * 10)
    my_ll.traver()

