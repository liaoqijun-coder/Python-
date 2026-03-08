# 1. 导包
from langchain_community.llms import Tongyi

# 2.创建提示词
prompt='你是谁'

# 3.创建大语言模型，并调用接口
llm=Tongyi(model='qwen-max',dashscope_api_key='sk-266cf1e2ce3d4af4852454aab3fc44df')

result=llm.invoke(prompt)

print(result)