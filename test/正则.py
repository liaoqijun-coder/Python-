import re
s='abcdefghijklmn'
r='[abc]'
result=re.findall(r,s)
print(result)
s1='abcdefg123445'
r1=r'\d'
result1=re.findall(r1,s1)
print(result1)
s2='abcdefgsaaadfcvsd'
