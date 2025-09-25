import streamlit as st
import pandas as pd
st.title("streamlit text input")
name=st.text_input("enter your name ")
age=st.slider("select your age:",0,100,25)
st.write("your age is:",age)
option=["python","java","c++","javascript"]
choice=st.selectbox("select your favourite programming language",option)
st.write("your favourite programming language is:",choice)
if name:
    st.write("hello ,{name}")
    uploaded_file=st.file_uploader("choose a file",type="csv")
    if uploaded_file is not None:
        df=pd.read_csv(uploaded_file)
        st.write(df)