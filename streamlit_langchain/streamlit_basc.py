import streamlit as st

# 1.搭建左侧的侧边栏
with st.sidebar:
    api_key=st.text_input('请输入你的Tongyi账号api KEY',type='password')

# 2. 设置标题
st.title("通义聊天机器人")
# 绘制一个分割线
st.divider()

# 3. 创建一个文本输出框，输出机器人的回答
with st.chat_message('assistant'):
    st.write('你好，我是你的ai助手，有什么可以帮助你')

#  4. 创建一个输入文本框，输入要提问的问题。
with st.chat_message('user'):
    st.write('你好')

# 6. 创建提问消息文本框
st.chat_input("请录入要提问的问题：")
