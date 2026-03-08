"""
概述：
    类似于列表，字典，集合推导式
目的：
    用一个生产一个，用一批生产一批，降低内存消耗
格式：
    方式一：推导式写法。
    方式二：yield关键字

如何从生成器中获取数据：
    方式一：next(),迭代方式，逐个获取
    方式二：for循环遍历
"""
# 1.回顾：列表推导式：

my_list=[i for i in range(10)]
print(my_list,type(my_list))

# 1.2.集合推导式
my_set={i for i in range(10)}
print(my_set,type(my_set))

# 1.3.字典推导式
my_dict={i:i*2 for i in range(10)}
print(my_dict,type(my_dict))

# 2.元组推导式就是生成器，没有元组推导式这种说法
print("-"*22)
my_generator1=(i for i in range(10))
print(my_generator1,type(my_generator1))
print("-"*22)
# 3.尝试从生成器中获取下一个元素
# 方式一：next()函数实现
print(next(my_generator1),type(next(my_generator1)))  # 0
print(next(my_generator1))  # 1
print(next(my_generator1))  # 2
print(next(my_generator1))  # 3
print(next(my_generator1))  # 4

# 方式二：使用for循环实现
print("-"*22)
for i in my_generator1:
    print(i)

#　4.查看内存占用
import sys      # system
list2=[i for i in range(1000000)]
# for i in list2:
#     print(i)
# g1=(i for i in range(1000000))
# for i in g1:
#     print(i)

# 查看内存占用
