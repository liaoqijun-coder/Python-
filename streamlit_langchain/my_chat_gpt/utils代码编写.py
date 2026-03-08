from langchain_community.llms import Tongyi
from langchain.chains import ConversationChain
from langchain.memory import ConversationBufferMemory

def get_response(prompt,memory,api_key):
    # 1.创建模型对象
    llm=Tongyi(model='qwen-max',dashscope_api_key=api_key)

    # 2.创建会话链对象
    chain=ConversationChain(llm=llm,memory=memory)

    # 3.调用会话链对象
    response=chain.invoke(prompt)
    return response['response']


# 在main函数里面测试

if __name__ == '__main__':
    prompt="世界最高峰是："
    api_key='sk-266cf1e2ce3d4af4852454aab3fc44df'
    memory=ConversationBufferMemory(return_messages=True)
    result=get_response(prompt,memory,api_key)
    print(result)


