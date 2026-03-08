import ollama
import streamlit as st
client=ollama.Client(host="http://localhost:11434")
st.title('聊天机器人')
st.divider()
#初始化历史记录
if 'messages' not in st.session_state:
    st.session_state['messages'] = []
prompt = st.chat_input('请输入你要问的问题：')
if prompt:
    #记录用户提问
    st.session_state['messages'].append({'role': 'user', 'content': prompt})
    for message in st.session_state['messages']:
        #渲染用户提问
        st.chat_message(message['role']).markdown(message['content'])
    with st.spinner('正在思考中：'):
        response=client.chat(
            model='deepseek-r1:7b',
            messages=[{'role': 'user', 'content': prompt}]
        )
        #记录模型回答
        st.session_state['messages'].append({'role': 'assistant', 'content': response['message']['content']})
        #渲染模型回答内容
        st.chat_message('assistant').markdown(response['message']['content'])

