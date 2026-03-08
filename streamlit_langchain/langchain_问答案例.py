# 导包
from langchain_community.llms import Tongyi

# 创建大语言模型
llm=Tongyi(model='qwen-max')

# while死循环
while True:
    prompt=input("请输入你要问的问题：")
    result=llm.invoke(prompt)
    print(result)