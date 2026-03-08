"""
校验邮箱是否是163,126，qq邮箱，格式为：数字，字母，_4到20位+@标记符+域名
"""
# 导包
import re
s1='hello@126.com'

# 正则校验
result=re.match(r'^[0-9a-zA-Z_]{4,20}@(qq|163|126)\.(cn|com)$',s1)

# 打印结果
if result:
    print(result.group(1))
else:
    print("未匹配")