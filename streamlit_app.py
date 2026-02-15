"""
Streamlit web interface for the AI agent
"""
import streamlit as st
from agent import run_agent
from agent_memory import chat_with_memory

st.title("AI Agent with Tools")

st.sidebar.title("Settings")
mode = st.sidebar.radio("Mode", ["Simple", "With Tools", "With Memory"])

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask me anything..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                if mode == "Simple":
                    response = run_agent(prompt)
                elif mode == "With Tools":
                    response = run_agent(prompt)
                else:
                    response = chat_with_memory(prompt)
                st.markdown(response)
            except Exception as e:
                st.error(f"Error: {e}")
                response = str(e)
    
    st.session_state.messages.append({"role": "assistant", "content": response})
