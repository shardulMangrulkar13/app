import streamlit as st

st.title("Studnet Form")
with st.form ("Studnet form "):
    name = st.text_input("Enter your Name")
    College =st.text_input("Enter Your College Name ")
    Age = st.number_input("Enter your Age ")
    email= st.text_input(" Enter your Email")
    st.checkbox("Select City", ["Nanded","Nashik","pune"])
