st.title("My AI Chatbot")
import streamlit as st
import ollama

st.title("My AI Chatbot")

if "history" not in st.session_state:
    st.session_state.history = []

for msg in st.session_state.history:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

user = st.chat_input("Type your message...")
if user:
    st.session_state.history.append({"role": "user", "content": user})
    with st.chat_message("user"):
        st.write(user)
st.title("My AI Chatbot")

    messages = [{"role": "system", "content": "You are a friendly, helpful assistant."}]
    messages += st.session_state.history
    response = ollama.chat(model="llama3.2", messages=messages)
    reply = response["message"]["content"]

    st.session_state.history.append({"role": "assistant", "content": reply})
    with st.chat_message("assistant"):
        st.write(reply)
