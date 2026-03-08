"""
规则：
1.必须1开头
2.恰好11位
3.第二位数字是3,4,5,6,7,8,9
4.纯数字
"""
# 1. 导包
import re
# 2.正则匹配
s1='13584848484'
result=re.match("r^1[3-9]\d{9}$",s1)
# 打印结果
if result:
    print(result.group())
else:
    print("未匹配")