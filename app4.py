import streamlit as st 

st.title("Simple Chatbot")
Question = st.text_input("Ask me Any thing ")
if st.button("Send"):
    st.write("You Asked ", Question)
    st.write("ChatBot is on the Process i will reply soon")