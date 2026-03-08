# 导包
from langchain_community.llms import Tongyi
from langchain.prompts import ChatPromptTemplate

# 创建大语言模型对象
llm=Tongyi(model='qwen-plus-latest')

# 创建消息类模板
prompt_template=ChatPromptTemplate(
    [('system',"你是一个专业的翻译机器，能够将{input_language}翻译成{output_language}"),
     ('human','文本内容{text}\n翻译风格{style}')
     ]
)

# 构建消息模板，传入参数得到具体的提示词prompt
text=input('请输入要翻译的内容:\n')
prompt_value=prompt_template.invoke(
    {
        'input_language':'英语',
        'output_language':'中文',
        'text':text,
        'style':'文言文'
    }
)

# 调用模型
result=llm.invoke(prompt_value)
print(f"翻译结果为：{result}")

