import streamlit as st 
x = st.number_input("Please enter the first number: ")
y = st.number_input("Please enter the second number: ")
result = x + y 
st.write("The result is:", result)