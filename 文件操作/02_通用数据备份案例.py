# # 1.采用字符加码表的方式
# with open('./data/bill.txt','r',encoding='utf-8') as scr_f,open('./data/copy_bill.txt','w',encoding='utf-8') as dest_f:
#     while True:
#         #在源文件中读取数据
#         data = scr_f.readline(1024)
#
#         if len(data) <= 0:
#             break
#         dest_f.write(data)
# print("拷贝成功")

# 2.方式二采用字节的方式，不能指定码表
# with open('./data/bill.txt','rb') as scr_f,open('./data/copy_bill.txt','wb') as dest_f:
#     while True:
#         #在源文件中读取数据
#         data = scr_f.readline(1024)
#
#         if len(data) <= 0:
#             break
#         dest_f.write(data)
# print("拷贝成功")

#采用方式三：API

#导包
import shutil
shutil.copy('./data/bill.txt','./data/copy_bill.txt')
