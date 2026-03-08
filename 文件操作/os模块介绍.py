import os
"""
介绍：
    全称：叫OperatingSystem,系统模块，主要操作文件或者文件夹，
"""
# 和文件相关
# 1.改名。
# os.rename('./data/bill.txt', './data/bill2.txt')

# 2.删除文件
# os.remove('./bill2.txt')

# 和文件夹相关
# 3.获取当前工作路径
# print(os.getcwd())

# 4.修改当前工作路径
# os.chdir('./data/copy_bill.txt')

# 5.创建文件夹
# os.mkdir('./data/copy_bill.txt')

# 6.删除文件夹（必须是空文件）
# os.rmdir('./data/')

# 删除有内容的文件夹
import shutil
# shutil.rmtree('./data/copy_bill.txt')

# 8.查看文件夹下的所有子级（不包括子级的子级）
print(os.listdir('./data/'))