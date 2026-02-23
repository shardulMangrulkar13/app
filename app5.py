import streamlit as st 

st.markdown("""
<style>
    .stButton > button {
        background-color: green;
        color: white;
    }
</style>
""", unsafe_allow_html=True)

st.title("Welcome to basic Streamlit")

age = st.slider("Select your age", 1, 100)

city = st.selectbox("Select your city", ["Nashik", "Nanded", "Nagpur", "Pune"])

if st.button("Show details"):
    st.write("Age:", age)
    st.write("City:", city)