from dotenv import load_dotenv
import streamlit as st
from langchain_openai import ChatOpenAI

load_dotenv()

st.set_page_config(
    page_title = 'ChatBot',
    page_icon='🤖',
    layout='centered'
)

st.title('Generative AI ChatBot')

# chat_history=[]
# for every user interaction in streamlit like the user typing a question and posting it the entire app will rerun, hence we lose the chat 
# history if we declare it as a simple variable, so we do this

if 'chat_history' not in st.session_state:
    st.session_state.chat_history=[]


for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message['content'])


llm=ChatOpenAI(
    model='gpt-5-mini',
    temperature='0.1'
)

user_prompt=st.chat_input("Ask something")

if user_prompt:
    st.chat_message('user').markdown(user_prompt)
    st.session_state.chat_history.append({"role":'user',"content":user_prompt})


    response=llm.invoke(
        input=[{'role':'system','content':'You are a helpful assistant'},*st.session_state.chat_history]
    )

    assistant_response=response.content
    st.session_state.chat_history.append({"role":'assistant',"content":assistant_response})

    with st.chat_message('assistant'):
        st.markdown(assistant_response)