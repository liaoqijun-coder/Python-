import ollama
from click import prompt

#获得ollama的客户端对象
client=ollama.Client(host="http://localhost:11434")

#列出有哪些可用模型
# print(f"可用的模型有{client.list()}")
# print('\n')
#
# #展示模型的详细信息
# print(f"模型的信息是{client.show('deepseek-r1:7b')}")
#
# #列出有哪些模型正在运行
# print(f'正在运行的模型有{client.ps()}')
while True:
    prompt=input("请输入你要问的问题:\n")
    response=client.chat(
        model='deepseek-r1:7b',
        messages=[{"role": "user","content": prompt}]
    )
    print(response['message']['content'])
