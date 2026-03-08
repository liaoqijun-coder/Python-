import re
s="1python mysql linux python"
result=re.match("python",s)
print(f"match的结果是{result}")
result1=re.search("python",s)
print(f"search的结果是{result1}")
result2=re.findall('python',s)
print(f"findall的结果是{result2}")