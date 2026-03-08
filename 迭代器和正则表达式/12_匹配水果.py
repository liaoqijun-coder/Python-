"""
|           代表: 或者
()          代表: 分组, 默认是: 0组 -> 代表整个正则, 然后数 左小括号即可, 是第几个左小括号, 就是第几组.
\n          代表: 根据组的编号, 获取该组的数据.
"""
import re
my_fruit=['apple','banana','mango','pear','cherries']
for fruit in my_fruit:
    result = re.match("apple|banana",fruit)
    if result:
        print(f"喜欢{fruit}")
    else:
        print(f"不喜欢{fruit}")


