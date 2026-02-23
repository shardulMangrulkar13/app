import streamlit as st

st.title("Simpele input app")
name = st.text_input("Enter Your ame ")

if st.button("Submit"):
    st.write("Hello ", name )