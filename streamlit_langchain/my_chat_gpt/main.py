import streamlit as st


from utils代码编写 import get_response
from langchain.memory import ConversationBufferMemory

# 1.绘制侧边栏
with st.sidebar:
    api_key=st.text_input("请输入你的api-key",type='password')
    st.markdown('[获取你的api-key](www.baidu.com)')


# 2.设置标题
st.title('通义聊天机器人')
# 3.

if  'memory' not in st.session_state:
    # 走到这里说明，没有记录，创建会话记忆体，即：记录聊天记录
    st.session_state['memory'] = ConversationBufferMemory()
    st.session_state['messages']=[{'role':'ai','content':'你好，有什么可以帮你'}]

# 4.创建消息区，遍历所属有会话记忆体的聊天记录，并打印
for message in st.session_state['messages']:
    # message的数据格式：{'role':'ai',"content":你好，有什么可以帮你}
    with st.chat_message(message['role']):
        st.write(message['content'])




# 4.创建文本框，接收用户录入的问题
prompt=st.chat_input("请输入你要问的问题")

# 5.判断用户的录入是否为空
if prompt:
    if not api_key:
        st.warning("请先输入api-key")
        st.stop()
    # 走到这里说明录入了api_key,
    # 把用户录入的信息录入到记忆体中
    st.session_state['messages'].append({'role':'human','content':'prompt'})
    #打印到消息区
    st.chat_message("human").markdown(prompt)

    #  调用函数获取ai的回答
    with st.spinner("ai正在思考中....."):
        response=get_response(prompt,st.session_state['memory'],api_key)

    # 把ai的回复加入到记忆体中
    st.session_state['messages'].append({'role':'ai','content':response})
    st.chat_message("ai").markdown(response)
