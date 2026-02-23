import streamlit as st 

st.title("Welcome to basic Streamlit")

age = st.slider("Select your age ", 1,100)

city =st.selectbox("Select your city ",["Nashik ","Nanded","Nagpur"," Pune " ])

if st.button("Show details"):
    st.write("age ",age)
    st.write("City",city)