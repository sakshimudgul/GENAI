import streamlit as st
from dotenv import load_dotenv
load_dotenv()

from langchain_google_genai import ChatGoogleGenerativeAI
llm = ChatGoogleGenerativeAI( model = "gemini-3.5-flash-lite")

st.title("AskBuddy - AI QnA Bot")
st.markdown("My QnA Bot with Langchain and Google Gemini !")
 

if "messages" not in st.session_state:
    st.session_state.messages = []


# What is Session State in Streamlit?
# Session State is a feature in Streamlit that stores information while a user is interacting with an application.

# In simple words, it helps your application remember previous data even when Streamlit reruns your Python code.
# 1. Why do we use Session State?
# Normally, Streamlit reruns the entire Python script whenever a user performs an action, such as clicking a button or entering a question.

for message in st.session_state.messages:
    role = message["role"]
    content = message["content"]    
    st.chat_message(role).markdown(content)



query = st.chat_input("Ask anything ?")
if query :
    st.session_state.messages.append({"role": "user", "content": query})
    st.chat_message("user").markdown(query)
    res = llm.invoke(query)
    st.chat_message("ai").markdown(res.text)
    st.session_state.messages.append({"role": "ai", "content": res.text})