import streamlit as st 

st.title("Basic Calculator ")
Number1 =st.number_input("Enter your First number ",step = 2, format= "%d" )
Number2 =st.number_input("Enter your Second  number",step =2 , format = "%d")

Operation =st.selectbox('Choose Op',["Add","Sub","Mult"])

if st.button("Calculate"):
    if Operation == "add":
        st.write(Number1+Number2)

    elif Operation =="Sub":
        st.write(Number1-Number2)

    elif Operation =="Mult":
        st.write(Number1*Number2)

