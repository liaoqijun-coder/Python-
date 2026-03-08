"""
有一份需要复制的文件1.txt,将他拷贝到2.txt,并过滤要求内容
"""

with open('./data/bill.txt','r',encoding='utf-8') as scr_f,open('./data/copy_bill.txt','w',encoding='utf-8') as dest_f:
    while True:
        #在源文件中读取数据
        data = scr_f.readline()
        if data[-3:-1] == '测试':
            continue
        if len(data) <= 0:
            break
        dest_f.write(data)