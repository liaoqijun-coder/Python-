#定义节点类
class Node():
    def __init__(self,item):
        self.item=item
        self.lchild=None
        self.rchild=None
#定义二叉树类
class binarytree():
    def __init__(self,root=None):
        self.root=root  #定义根节点
    #添加元素
    def add(self,item):
        if self.root is None:
            self.root=Node(item)
            return
        queue=[]
        queue.append(self.root)
        while True:
            #弹出队列中的第一个元素
            node=queue.pop(0)
            #判断左子树是否为空
            if node.lchild is None:
                #走这里说明左子树为空封装好节点添加到这里，并且放回结束
                node.lchild=Node(item)
                return
            else:
                #走这里说明左子树不为空，添加到队列中
                queue.append(node.lchild)
            #判断右子树和左子树同理
            if node.rchild is None:
                node.rchild=Node(item)
                return
            else:
                queue.append(node.rchild)
    #定义函数，广度优先，逐层便利遍历二叉树
    def Breadth_trave(self):
        #从根节点开始，判断根节点是否存在
        if self.root is not None:
            queue=[]
            queue.append(self.root)
            while len(queue)>0:
                #弹出队头元素
                node=queue.pop(0)
                print(node.item)
                #判断左子树是否为空，不为空加入队列
                if node.lchild is not None:
                    queue.append(node.lchild)
                if node.rchild is not None:
                    queue.append(node.rchild)
    #定义函数，实现深度遍历————前序 根左右
    def preorder(self,root):
        if root is not None:
            #先访问根节点
            print(root.item,end=' ')
            self.preorder(root.lchild)#递归访问左子树
            self.preorder(root.rchild)#递归访问右子树
    #定义函数，实现深度遍历————中序 左根右
    def inorder(self,root):
        if root is not None:
            #先访问根节点
            self.inorder(root.lchild)#递归访问左子树
            print(root.item,end=' ')
            self.inorder(root.rchild)#递归访问右子树
    #定义函数，实现深度遍历————后序 左右根
    def postorder(self,root):
        if root is not None:
            #先访问根节点
            self.postorder(root.lchild)#递归访问左子树
            self.postorder(root.rchild)#递归访问右子树
            print(root.item,end=' ')


#定义测试方法
def demo1_测试节点和二叉树类():
    # n1=node('小明')
    # print(n1)
    # print(n1.item)
    # print(n1.rchild)
    # print(n1.lchild)
    # print('-'*22)
    # my_bt=binarytree(n1)
    # print(my_bt)
    # print(my_bt.root)
    # print(my_bt.root.item)
    print('-'*22)
#模拟队列
def demo2_测试队列():
    queue=[1,2,3,4,5]

    print(queue.pop(0))
    print(queue)
def demo3_添加元素并且遍历():
    #定义二叉树
    bt=binarytree()
    bt.add(1)
    bt.add(2)
    bt.add(3)
    bt.add(4)
    bt.add(5)
    bt.Breadth_trave()
def demo4_深度遍历():
    bt=binarytree()
    bt.add(1)
    bt.add(2)
    bt.add(3)
    bt.add(4)
    bt.add(5)
    print('前序遍历：')

    bt.preorder(bt.root)
    print('\n中序遍历：')
    bt.inorder(bt.root)
    print('\n后序序遍历：')
    bt.postorder(bt.root)

#在main函数里面测试
if __name__ == '__main__':
    # demo1_测试节点和二叉树类()
    # demo2_测试队列()
    # demo3_添加元素并且遍历()
    demo4_深度遍历()
