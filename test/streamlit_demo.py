import streamlit as st
import time
st.title('聊天机器人')
#分割线
st.divider()

if 'messages' not in st.session_state:
    st.session_state['messages'] = []
if 'counter' not in st.session_state:
    st.session_state['counter'] = 1
prompt=st.chat_input('请输入你要问的问题：')
if prompt :
    st.session_state['messages'].append({'role': 'user','content': prompt})
    for message in st.session_state['messages']:
        st.chat_message(message['role']).markdown(message['content'])

    with st.spinner('思考中'):
        time.sleep(1)
        response = f'我不会{st.session_state["counter"]}'
        st.session_state['messages'].append({'role': 'assistant', 'content': prompt})
        st.session_state['counter'] += 1
        st.chat_message('assistant').markdown(response)