import streamlit as st

st.title("My First Calculator")

num1 = st.number_input("Enter first number")

num2 = st.number_input("Enter second number")

operation = st.selectbox(
    "Select operation",
    ["Addition", "Subtraction", "Multiplication", "Division"]
)

if st.button("Calculate"):

    # WRITE YOUR PYTHON LOGIC BELOW THIS LINE
