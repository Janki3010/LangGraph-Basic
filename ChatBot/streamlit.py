from langchain_core.messages import HumanMessage
import streamlit as st
from langgraph_backend import chatbot

CONFIG = {'configurable': {'thread_id': 'thread-1'}}

if 'message_history' not in st.session_state:
    st.session_state['message_history'] = []


for message in st.session_state['message_history']:
    with st.chat_message(message['role']):
        st.text(message['msg'])

user_input = st.chat_input('Type here')

if user_input:
    st.session_state['message_history'].append({"role": "user", "msg": user_input})
    with st.chat_message('user'):
        st.text(user_input)

    # response = chatbot.invoke({"messages": [HumanMessage(content=str(user_input))]}, config=CONFIG)
    # ai_message = response["messages"][-1].content

    # st.session_state['message_history'].append({"role": "assistant", "msg": ai_message})

    with st.chat_message('assistant'):
        ai_message = st.write_stream(
          message_chunk.content  for message_chunk, metadata in chatbot.stream(
              {'messages': [HumanMessage(content=str(user_input))]},
              config=CONFIG,
              stream_mode='messages'
             )
        )
    st.session_state['message_history'].append({"role": "assistant", "msg": ai_message})