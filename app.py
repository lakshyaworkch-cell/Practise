import streamlit as st

st.title("My First Application")

st.write("Welcome to my Python learning journey!")

name = st.text_input("What is your name?")

if st.button("Submit"):
    st.success(f"Hello {name}!")
